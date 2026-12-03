from locust import HttpUser, between, task


class ObjectUser(HttpUser):
    object_id = None
    wait_time = between(1, 3)

    def create_object(self):
        body = {"name": "Locust Object",
                "data": {"color": "black", "size": "big"}}

        response = self.client.post("/object", json=body, name="POST /object")

        if response.status_code == 200:
            self.object_id = response.json()["id"]

    def ensure_object(self):
        if self.object_id is None:
            self.create_object()

    def on_start(self):
        self.create_object()

    @task(3)
    def get_object(self):
        self.ensure_object()

        if self.object_id is not None:
            self.client.get(f"/object/{self.object_id}",
                            name="GET /object/[id]")

    @task(1)
    def put_object(self):
        self.ensure_object()

        if self.object_id is not None:
            body = {
                "name": "Updated Locust Object",
                "data": {"color": "grey", "size": "small"},
            }

            self.client.put(
                f"/object/{self.object_id}", json=body, name="PUT /object/[id]"
            )

    @task(2)
    def patch_object(self):
        self.ensure_object()

        if self.object_id is not None:
            body = {"name": "Patched Locust Object"}

            self.client.patch(
                f"/object/{self.object_id}",
                json=body,
                name="PATCH /object/[id]"
            )

    @task(1)
    def delete_object(self):
        self.ensure_object()

        if self.object_id is not None:
            response = self.client.delete(
                f"/object/{self.object_id}", name="DELETE /object/[id]"
            )

            if response.status_code == 200:
                self.object_id = None

    def on_stop(self):
        if self.object_id is not None:
            self.client.delete(f"/object/{self.object_id}",
                               name="DELETE cleanup")
