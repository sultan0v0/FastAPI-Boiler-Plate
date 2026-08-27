class ApplicationException(Exception):

    def __init__(self, message: str = "Ошибка бизнес-логики"):
        self.message = message
        super().__init__(self.message)
