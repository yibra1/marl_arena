from environment.world import World
from environment.agent import Hunter, Hider


def main():
    print("Starting MARL arena...")
    print("Environment loading...")


    world = World(width=10,height=10,max_steps=20)

    hunter_1 = Hunter(name="hunter_1")
    hunter_2 = Hunter(name="hunter_2")
    hider = Hider(name="hider")

    world.add_agent(hunter_1)
    world.add_agent(hunter_2)
    world.add_agent(hider)
    world.run()



if __name__ == "__main__":
    main()