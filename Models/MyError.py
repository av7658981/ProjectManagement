

class AccessError(Exception):
    def __init__(self ,message="Unauthorized access"):
        self.message=message
        super().__init__(self.message)


class ConnectionError(Exception):
    def __init__(self ,message="please connect"):
        self.message=message
        super().__init__(self.message)


class DataError(Exception):
    def __init__(self ,message="Illegal details"):
        self.message=message
        super().__init__(self.message)