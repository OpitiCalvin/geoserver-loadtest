import random

class MixedScenario:
    def __init__(self, scenarios):
        self.scenarios = scenarios

    def execute(self):
        scenario = random.choice(self.scenarios)
        scenario.execute()