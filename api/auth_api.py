import json


class AuthApi:
    REGISTER_URL = "/auth-api/api/v3/flows/executor/book-club-registration/"

    def __init__(self, request_context):
        self.request_context = request_context

    def register_user(self, username, password):
        return self.request_context.post(
            self.REGISTER_URL,
            data=json.dumps(
                {
                    "component": "ak-stage-prompt",
                    "username": username,
                    "password": password,
                }
            ),
            headers={"Content-Type": "application/json"},
        )
