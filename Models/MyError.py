

class MyError(Exception):
    def __init__(self ,message="This is custom error"):
        self.message=message
        super().__init__(self.message)
