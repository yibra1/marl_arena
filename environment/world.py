import random
from environment.agent import Agent


class World:
    def __init__(self, width: int, height: int, max_steps: int = 50):
        self.width = width
        self.height = height
        self.max_steps = max_steps
        self.agents: list[Agent] = []
        self.current_step = 0

    def add_agent(self, agent: Agent) -> None:
        self.agents.append(agent)

    def reset(self) -> None:
        self.current_step = 0
        used_positions = set()

        for agent in self.agents:
            while True:
                x = random.randint(0, self.width - 1)
                y = random.randint(0, self.height - 1)

                if (x, y) not in used_positions:
                    used_positions.add((x, y))
                    agent.set_position(x, y)
                    break

        print("\n=== WORLD RESET ===")
        self.print_state()
        self.render_grid()

    def move_agent(self, agent: Agent, dx: int, dy: int) -> None:
        new_x = max(0, min(self.width - 1, agent.position.x + dx))
        new_y = max(0, min(self.height - 1, agent.position.y + dy))
        agent.set_position(new_x, new_y)

    def step(self) -> bool:
        self.current_step += 1
        print(f"\n--- Step {self.current_step} ---")

        for agent in self.agents:
            dx, dy = agent.choose_action()
            self.move_agent(agent, dx, dy)
            print(f"{agent.name} moves to ({agent.position.x}, {agent.position.y})")

        self.print_state()
        self.render_grid()

        if self.is_hider_captured():
            print("\nHider captured! Hunters win.")
            return True

        if self.current_step >= self.max_steps:
            print("\nMaximum number of steps reached. Hider survives.")
            return True

        return False

    def is_hider_captured(self) -> bool:
        hider = self.get_hider()
        hunters = self.get_hunters()

        if hider is None:
            raise ValueError("No hider found in the world.")

        for hunter in hunters:
            if hunter.position.x == hider.position.x and hunter.position.y == hider.position.y:
                return True

        return False

    def get_hider(self) -> Agent | None:
        for agent in self.agents:
            if agent.role == "hider":
                return agent
        return None

    def get_hunters(self) -> list[Agent]:
        return [agent for agent in self.agents if agent.role == "hunter"]

    def print_state(self) -> None:
        for agent in self.agents:
            print(agent)

    def render_grid(self) -> None:
        grid = [["." for _ in range(self.width)] for _ in range(self.height)]

        for agent in self.agents:
            x = agent.position.x
            y = agent.position.y

            symbol = "H" if agent.role == "hunter" else "E"
            grid[y][x] = symbol

        print("\nGrid:")
        for row in grid:
            print(" ".join(row))

    def run(self) -> None:
        self.reset()

        done = False
        while not done:
            done = self.step()