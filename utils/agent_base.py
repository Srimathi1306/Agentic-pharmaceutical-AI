class BaseAgent:
    def __init__(self, name):
        self.name = name

    def process(self, query):
        """
        Process the query and return results.
        Subclasses should implement this method.
        """
        raise NotImplementedError("Subclasses must implement process method")

    def __str__(self):
        return f"{self.name} Agent"