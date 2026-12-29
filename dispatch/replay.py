"""One order, one store and one courier. All event IDs are synthetic."""
from dataclasses import dataclass, field

@dataclass
class Order:
    stage: str = 'new'
    courier: str = ''
    seen: dict = field(default_factory=dict)

    def apply(self, event_id, role, action, courier=''):
        payload = (role, action, courier)
        if event_id in self.seen:
            return 'duplicate' if self.seen[event_id] == payload else 'conflict'
        if self.stage in ('delivered', 'cancelled'):
            return 'terminal'
        if action == 'cancel' and role == 'buyer' and self.stage in ('new', 'accepted'):
            self.stage = 'cancelled'
        elif (self.stage, role, action) == ('new', 'merchant', 'accept'):
            self.stage = 'accepted'
        elif (self.stage, role, action) == ('accepted', 'merchant', 'ready'):
            self.stage = 'ready'
        elif (self.stage, role, action) == ('ready', 'admin', 'assign') and courier:
            self.stage, self.courier = 'assigned', courier
        elif role == 'courier' and courier and courier == self.courier:
            next_stage = {('assigned', 'collect'): 'in_transit', ('in_transit', 'drop'): 'delivered'}
            if (self.stage, action) not in next_stage:
                return 'out_of_sequence'
            self.stage = next_stage[self.stage, action]
        else:
            return 'blocked'
        self.seen[event_id] = payload
        return 'applied'

    def views(self):
        return (
            self.stage,
            'released' if self.stage in ('in_transit', 'delivered') else self.stage,
            self.courier or 'unassigned',
            len(self.seen),
        )


def check():
    order = Order()
    rows = [
        ('01','merchant','accept','','applied','accepted'),
        ('02','admin','assign','A','blocked','accepted'),
        ('03','merchant','ready','','applied','ready'),
        ('02','admin','assign','A','applied','assigned'),
        ('04','courier','drop','A','out_of_sequence','assigned'),
        ('05','courier','collect','B','blocked','assigned'),
        ('06','courier','collect','A','applied','in_transit'),
        ('06','courier','collect','A','duplicate','in_transit'),
        ('06','courier','drop','A','conflict','in_transit'),
        ('07','buyer','cancel','','blocked','in_transit'),
        ('08','courier','drop','A','applied','delivered'),
        ('09','merchant','ready','','terminal','delivered'),
    ]
    print('id,role,action,actor,result,buyer_status,store_status,courier,applied_count')
    for event_id, role, action, who, result, stage in rows:
        before = order.views()
        observed = order.apply(event_id, role, action, who)
        assert observed == result and order.stage == stage
        if observed != 'applied':
            assert order.views() == before
        print(','.join(map(str, (event_id, role, action, who, observed, *order.views()))))
    assert order.views() == ('delivered', 'released', 'A', 5)
    cancelled = Order()
    assert cancelled.apply('x', 'buyer', 'cancel') == 'applied'
    assert cancelled.apply('y', 'merchant', 'accept') == 'terminal'
    assert cancelled.views() == ('cancelled', 'cancelled', 'unassigned', 1)


if __name__ == '__main__':
    check()
