import spade
import asyncio
import time
from disaster_environment import DisasterEnvironment
from disaster_logger import DisasterLogger
from sensor_agent import SensorAgent

async def main():
    print("====================================================")
    print("   DISASTER RESPONSE MULTI-AGENT SIMULATION        ")
    print("====================================================\n")

    # 1. Initialize core components
    env = DisasterEnvironment()
    logger = DisasterLogger()
    
    # 2. Setup the Sensor Agent with your verified credentials
    # Replace 'Dcit40307' with your actual password if different
    agent = SensorAgent("erskine@xmpp.jp", "Dcit40307", env, logger)
    
    print("[SYSTEM] Components initialized. Starting Agent...")
    
    # 3. Start the simulation
    await agent.start(auto_register=False)
    
    print("[SYSTEM] Simulation is now active. Monitoring 7 locations...")
    print("[SYSTEM] Press Ctrl+C to stop the simulation and generate final report.\n")

    try:
        # Keep the simulation running to observe the 5s and 15s behaviours
        # You can change this duration or keep it running indefinitely
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\n[SYSTEM] Stopping simulation...")
    finally:
        # 4. Clean shutdown and final report generation
        await agent.stop()
        print("\n[SYSTEM] Simulation stopped.")
        print(f"[SYSTEM] Reports generated in: lab_2/disaster_logs/reports/")
        print("====================================================")

if __name__ == "__main__":
    spade.run(main())