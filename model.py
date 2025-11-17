# model.py
# This is the 100% correct baseline code from the mesa-schelling-example repo.

import random

from mesa import Model, Agent
from mesa.time import RandomActivation
from mesa.space import SingleGrid
from mesa.datacollection import DataCollector


class SchellingAgent(Agent):
    """
    Schelling segregation agent
    """

    # In Mesa 2.x, the signature is (unique_id, model)
    def __init__(self, unique_id, model, agent_type):
        """
        Create a new Schelling agent.
        """
        super().__init__(unique_id, model)
        # self.pos is set by the grid.place_agent() call, not here.
        self.type = agent_type

    def step(self):
        similar = 0
        # CORRECTED: Use iter_neighbors instead of neighbor_iter
        for neighbor in self.model.grid.iter_neighbors(self.pos, moore=True):
            if neighbor.type == self.type:
                similar += 1

        # If unhappy, move:
        if similar < self.model.homophily:
            self.model.grid.move_to_empty(self)
        else:
            self.model.happy += 1


class SchellingModel(Model):
    """
    Model class for the Schelling segregation model.
    """

    def __init__(self, height, width, density, minority_pc, homophily):
        """ """
        # CRITICAL: Initialize the parent Model class first
        super().__init__()

        self.height = height
        self.width = width
        self.density = density
        self.minority_pc = minority_pc
        self.homophily = homophily

        self.schedule = RandomActivation(self)
        self.grid = SingleGrid(height, width, torus=True)

        self.happy = 0
        self.datacollector = DataCollector(
            {"happy": lambda m: m.happy},  # Model-level count of happy agents
        )

        self.running = True

        # Set up agents
        # THIS IS THE CORRECTED LOOP:
        for cell_content, (x, y) in self.grid.coord_iter():
            if random.random() < self.density:
                if random.random() < self.minority_pc:
                    agent_type = 1
                else:
                    agent_type = 0
                
                # We create the agent with a NEW unique ID
                agent = SchellingAgent(self.next_id(), self, agent_type)
                
                # We place the agent on the grid and add it to the scheduler
                self.grid.place_agent(agent, (x, y))
                self.schedule.add(agent)

    def step(self):
        """
        Run one step of the model. If All agents are happy, halt the model.
        """
        self.happy = 0  # Reset counter of happy agents
        self.schedule.step()
        self.datacollector.collect(self)
        if self.happy == self.schedule.get_agent_count():
            self.running = False