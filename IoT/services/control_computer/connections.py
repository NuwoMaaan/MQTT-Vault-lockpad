from datetime import datetime
import time
import threading

class Connection:
    def __init__(self, client_id: str):
        self.client_id = client_id
        self.is_connected = False
        self.timestamp = datetime.now()

class ConnectionPool:
    def __init__(self):
        self.connections: dict[str, Connection] = {}
        self.health_check_interval = 30 
        self.health_check_thread = threading.Thread(target=self._health_check_loop, daemon=True).start()

    def _health_check_loop(self):
        while True:
            time.sleep(self.health_check_interval)
            self.health_check()

    def health_check(self) -> None:
            current_time = datetime.now()
            for client_id, conn in list(self.connections.items()):
                time_diff = (current_time - conn.timestamp).total_seconds()
                if time_diff > self.health_check_interval:  
                    print(f"Connection with client_id '{client_id}' is inactive, Removing...")
                    self.remove_connection(client_id)

    def add_connection(self, client_id: str) -> None:
        conn = Connection(client_id)
        conn.is_connected = True
        self.connections[client_id] = conn
        print(f"Connection '{client_id}' added.")

    def check_connection(self, client_id: str) -> bool:
        if client_id in self.connections:
            self.connections[client_id].timestamp = datetime.now() 
            return True
        return False


    def get_connection(self, client_id: str) -> Connection:
        return self.connections.get(client_id)

    def remove_connection(self, client_id: str) -> None:
        if client_id in self.connections:
            del self.connections[client_id]

    def is_connected(self, client_id: str) -> bool:
        conn = self.connections.get(client_id)
        return conn.is_connected if conn else False

    