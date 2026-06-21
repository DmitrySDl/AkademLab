import random
from typing import Tuple
import matplotlib.pyplot as plt

class VacuumWorld3:
    def __init__(self, initial_dirty: Tuple[bool,bool,bool], agent_pos: int = 0):
        self.cells = [
            bool(initial_dirty[0]),
            bool(initial_dirty[1]),
            bool(initial_dirty[2])
        ]
        self.agent_pos= agent_pos

# восприятие мира
    def get_percept(self)-> Tuple[str,str]:
        locations = ['A','B','C']

        loc = locations[self.agent_pos]
        status = 'Dirty' if self.cells[self.agent_pos] else 'Clean'

        return loc,status

    # действия пылесоса
    def apply_action(self, action):
        if action =='Suck':
            self.cells[self.agent_pos] = False

        elif action =="Right":
            if self.agent_pos <2:
                self.agent_pos = self.agent_pos + 1

        elif action =='Left':
            if self.agent_pos > 0:
                self.agent_pos = self.agent_pos - 1

        elif action =='NoOp':
            pass

    def get_state(self):
        return {
            'A': 'Dirty' if self.cells[0] else 'Clean',
            'B': 'Dirty' if self.cells[1] else 'Clean',
            'C': 'Dirty' if self.cells[2] else 'Clean',
            'agent_pos': self.agent_pos
        }

    def reward(self):
        score = 0

        if not self.cells[0]:
            score+=1

        if not self.cells[1]:
            score+= 1

        if not self.cells[2]:
            score += 1

        return score

    def add_random_dirt(self):
        if random.random()< 0.2:
            cell = random.randint(0,2)
            self.cells[cell] = True


class ReflexAgent:

    def __init__(self):
        self.direction = 'Right'


    def act(self, percept):
        loc, status = percept

        if status == 'Dirty':
            return 'Suck'

        if loc =='C':
            self.direction = 'Left'

        if loc =='A':
            self.direction = 'Right'

        return self.direction

class NoOpAgent:
    def act(self,percept):
        return 'NoOp'

class RandomAgent:
    def act(self,percept):
        actions = ['Suck', 'Left', 'Right']
        return random.choice(actions)

def simulate(world, agent, steps=10):
    log = []
    total_reward = 0

    for step in range(steps):
        percept = world.get_percept()
        action = agent.act(percept)
        world.apply_action(action)

        world.add_random_dirt()

        reward = world.reward()
        total_reward = total_reward + reward

        log.append({
            'steps': step,
            'percept': percept,
            'action': action,
            'state': world.get_state(),
            'reward': reward
        })
    return log, total_reward

def test_agent(agent_class, runs=10):
    total = 0

    for i in range(runs):
        world = VacuumWorld3((True, False, True), agent_pos=0)
        agent = agent_class()

        log, reward = simulate(world, agent, steps=20)

        total += reward

    return total / runs



# def plot_rewards(log):
#     rewards = []
#
#     for entry in log:
#         rewards.append(entry['reward'])
#
#     plt.plot(rewards)
#
#     plt.title("Reward by steps")
#     plt.xlabel("Step")
#     plt.ylabel("Reward")
#
#     plt.grid(True)
#
#     plt.show()

def plot_average_rewards():
    agents = ['Reflex', 'Random', 'NoOp']

    rewards = [
        test_agent(ReflexAgent),
        test_agent(RandomAgent),
        test_agent(NoOpAgent)
    ]

    plt.bar(agents, rewards)

    plt.title("Average reward of agents")
    plt.xlabel("Agent")
    plt.ylabel("Average reward")

    plt.grid(True)

    plt.show()

if __name__ == "__main__":

    world = VacuumWorld3((True, False, True), agent_pos=0)
    agent = ReflexAgent()

    log, total = simulate(world, agent, steps=20)
    # plot_rewards(log)
    print("ReflexAgent:", total)

    world = VacuumWorld3((True, False, True), agent_pos=0)
    agent = RandomAgent()

    log, total = simulate(world, agent, steps=20)
    # plot_rewards(log)
    print("RandomAgent:", total)

    world = VacuumWorld3((True, False, True), agent_pos=0)
    agent = NoOpAgent()

    log, total = simulate(world, agent, steps=20)
    # plot_rewards(log)
    print("NoOpAgent:", total)

    print("Average ReflexAgent:", test_agent(ReflexAgent))
    print("Average RandomAgent:", test_agent(RandomAgent))
    print("Average NoOpAgent:", test_agent(NoOpAgent))
    plot_average_rewards()