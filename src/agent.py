import time
import logging

class Agent:
    def __init__(self, name, interval=5):
        self.name = name
        self.interval = interval
        self.running = False
        self.setup_logging()

    def setup_logging(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(self.name)

    def start(self):
        self.logger.info(f"Agent {self.name} startuje...")
        self.running = True
        try:
            while self.running:
                self.perform_task()
                time.sleep(self.interval)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        self.logger.info("Zastavuji agenta...")
        self.running = False

    def perform_task(self):
        """Tuto metodu přepište v konkrétní implementaci agenta."""
        self.logger.info("Agent pracuje... (tep)")
