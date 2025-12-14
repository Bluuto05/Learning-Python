class Function:
    def __init__(self, name, exception=False):
        self.name=name
        if exception==False or exception.lower=="yes":
            self._exception=True
        else:
            self._exception=False