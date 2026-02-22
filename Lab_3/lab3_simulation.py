import spade
import asyncio
import sys
import os

# Link to Lab 2 environment structure [cite: 88]
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from lab_2.disaster_environment import DisasterEnvironment
from rescue_agent import RescueAgent

async def main():
    print("====================================================")
    print("   LAB 3: REACTIVE AGENT (FSM) SIMULATION          ")
    print("====================================================\n")

    env = DisasterEnvironment()
    
    # Use verified student credentials
    agent = RescueAgent("erskine@xmpp.jp", "Dcit40307", env)
    
    print("[SYSTEM] Starting Agent. Observing Goal-Directed Behavior...")
    await agent.start(auto_register=False)
    
    try:
        # Run for 45 seconds to capture dynamic transitions for the deliverable
        await asyncio.sleep(45)
    except KeyboardInterrupt:
        pass
    finally:
        await agent.stop()
        print("\n[SYSTEM] Simulation stopped.")

if __name__ == "__main__":
    spade.run(main())
