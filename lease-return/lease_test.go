// A deterministic lease model for one job, with time in logical ticks.
package lease

import (
	"sync"
	"testing"
)

type lease struct {
	worker string
	fence  uint64
}
type job struct {
	mu     sync.Mutex
	active lease
	until  int
	done   bool
	output string
}

func (j *job) claim(worker string, now int) (lease, bool) {
	j.mu.Lock()
	defer j.mu.Unlock()
	if j.done || now < j.until {
		return lease{}, false
	}
	j.active = lease{worker, j.active.fence + 1}
	j.until = now + 5
	return j.active, true
}
func (j *job) publish(l lease, now int, value string) bool {
	j.mu.Lock()
	defer j.mu.Unlock()
	if j.done || j.active != l || now >= j.until {
		return false
	}
	j.done, j.output = true, value
	return true
}

func TestWorkerReturns(t *testing.T) {
	var j job
	a1, ok := j.claim("A", 0)
	if !ok {
		t.Fatal("first claim failed")
	}
	if _, ok := j.claim("B", 4); ok {
		t.Fatal("stole live lease")
	}
	if j.publish(a1, 5, "expired") {
		t.Fatal("expiry must be exclusive")
	}
	b, ok := j.claim("B", 5)
	if !ok {
		t.Fatal("second claim failed")
	}
	a2, ok := j.claim("A", 10)
	if !ok || a1.worker != a2.worker || a1.fence == a2.fence {
		t.Fatal("invalid test trace")
	}
	t.Logf("owner-only comparison accepts stale A: %v", a1.worker == j.active.worker)
	if j.publish(a1, 11, "stale A") || j.publish(b, 11, "stale B") {
		t.Fatal("stale write")
	}
	if !j.publish(a2, 11, "current A") || j.publish(a2, 12, "duplicate") || j.output != "current A" {
		t.Fatal("wrong result")
	}
	if _, ok := j.claim("C", 16); ok {
		t.Fatal("reopened completed job")
	}
}

func TestConcurrentRetries(t *testing.T) {
	var j job
	l, ok := j.claim("A", 0)
	if !ok {
		t.Fatal("missing lease")
	}
	start := make(chan struct{})
	results := make(chan bool, 32)
	for i := 0; i < 32; i++ {
		go func() { <-start; results <- j.publish(l, 1, "done") }()
	}
	close(start)
	accepted := 0
	for i := 0; i < 32; i++ {
		if <-results {
			accepted++
		}
	}
	if accepted != 1 {
		t.Fatalf("accepted %d", accepted)
	}
	t.Logf("%d of 32 attempts committed", accepted)
}
