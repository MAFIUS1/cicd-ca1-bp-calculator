from locust import HttpUser, task, between


class BPCalculatorUser(HttpUser):
    wait_time = between(1, 2)

    @task(1)
    def home_page(self):
        self.client.get("/")

    @task(3)
    def calculate_low_bp(self):
        self.client.post("/", data={"systolic": "80", "diastolic": "50"})

    @task(4)
    def calculate_ideal_bp(self):
        self.client.post("/", data={"systolic": "110", "diastolic": "70"})

    @task(3)
    def calculate_prehigh_bp(self):
        self.client.post("/", data={"systolic": "130", "diastolic": "85"})

    @task(3)
    def calculate_high_bp(self):
        self.client.post("/", data={"systolic": "150", "diastolic": "95"})

    @task(1)
    def health_check(self):
        self.client.get("/health")

    @task(1)
    def metrics_check(self):
        self.client.get("/metrics")
