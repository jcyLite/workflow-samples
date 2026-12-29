"""A synthetic concurrency test, using a fresh local database per run."""
import json
import sqlite3
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier, Thread
from urllib.error import HTTPError
from urllib.request import Request, build_opener, ProxyHandler


class LocalServer(ThreadingHTTPServer):
    request_queue_size = 32


class Booking(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != '/reserve':
            return self.send_error(404)
        size = int(self.headers.get('Content-Length', 0))
        if not 0 < size < 512:
            return self.send_error(400)
        key, slot = json.loads(self.rfile.read(size))
        with closing(sqlite3.connect(self.server.path, timeout=10)) as db, db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT slot FROM holds WHERE ticket=?', (key,)).fetchone()
            if row:
                code, result = (200, 'replay') if row == (slot,) else (409, 'changed')
            else:
                try:
                    db.execute('INSERT INTO holds VALUES (?,?)', (key, slot))
                    code, result = 201, 'created'
                except sqlite3.IntegrityError:
                    code, result = 409, 'occupied'
        self.send_response(code)
        self.end_headers()
        self.wfile.write(result.encode())

    def log_message(self, *args):
        pass


def test():
    with TemporaryDirectory() as folder, LocalServer(('127.0.0.1', 0), Booking) as server:
        server.path = Path(folder) / 'demo.db'
        with closing(sqlite3.connect(server.path)) as db:
            db.execute('CREATE TABLE holds(ticket TEXT PRIMARY KEY, slot TEXT UNIQUE)')
        Thread(target=server.serve_forever, daemon=True).start()

        def send(key, slot='09:00'):
            req = Request(f'http://127.0.0.1:{server.server_port}/reserve',
                          data=json.dumps([key, slot]).encode())
            try:
                response = build_opener(ProxyHandler({})).open(req, timeout=15)
            except HTTPError as error:
                response = error
            with response:
                return response.status, response.read().decode()

        gate = Barrier(12)

        def race(key):
            gate.wait(timeout=10)
            return send(key)

        try:
            with ThreadPoolExecutor(12) as pool:
                results = list(pool.map(race, map(str, range(12))))
            assert Counter(results) == {(201, 'created'): 1, (409, 'occupied'): 11}
            winner = str(results.index((201, 'created')))
            assert send(winner) == (200, 'replay')
            assert send(winner, '10:00') == (409, 'changed')
            with closing(sqlite3.connect(server.path)) as db:
                assert db.execute('SELECT * FROM holds').fetchall() == [(winner, '09:00')]
            print('12 competing requests | 1 created | 11 occupied')
            print('Retry returned 200 | changed slot returned 409 | 1 row')
        finally:
            server.shutdown()


if __name__ == '__main__':
    test()
