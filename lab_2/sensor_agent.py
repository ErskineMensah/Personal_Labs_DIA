import spade
from spade.behaviour import PeriodicBehaviour, OneShotBehaviour
import asyncio
from disaster_environment import DisasterEnvironment
from disaster_logger import DisasterLogger

class SensorAgent(spade.agent.Agent):
    def __init__(self, jid, password, environment, logger):
        super().__init__(jid, password)
        self.environment = environment
        self.logger = logger
        self.active_events = []
        self.total_event_count = 0

    # 1. SensorInitializationBehaviour (One-time setup)
    class SensorInitializationBehaviour(OneShotBehaviour):
        async def run(self):
            print(f"[{self.agent.jid}] Initializing sensor configuration...")
            print(f"[{self.agent.jid}] Status: Sensor Agent Ready.")

    # 2. EnvironmentMonitorBehaviour (5-second intervals)
    class EnvironmentMonitorBehaviour(PeriodicBehaviour):
        async def run(self):
            print(f"\n--- Monitoring Cycle: Checking {len(self.agent.environment.locations)} Locations ---")
            for location in self.agent.environment.locations:
                readings = self.agent.environment.get_readings(location)
                
                # Check for detection triggers
                event = self.agent.environment.evaluate_disaster(readings)
                
                if event:
                    event["location"] = location
                    event_id = self.agent.logger.log_event(event)
                    self.agent.active_events.append(event)
                    self.agent.total_event_count += 1
                    
                    print(f"🚨 DISASTER EVENT DETECTED 🚨")
                    print(f"  Type: {event['type']} | Location: {location} | Severity: {event['severity']}")
                else:
                    # Normal monitoring output as per Example Output
                    print(f"[MONITOR] {location}: Temp: {readings['temperature']}°C | Seismic: {readings['seismic_activity']} | Condition: NORMAL")

    # 3. StatusReportBehaviour (15-second intervals)
    class StatusReportBehaviour(PeriodicBehaviour):
        async def run(self):
            print(f"\n===== PERIODIC STATUS REPORT =====")
            print(f"Total Events Detected: {self.agent.total_event_count}")
            print(f"Currently Tracking: {len(self.agent.active_events)} active alerts")
            print(f"Location Coverage: 100% ({len(self.agent.environment.locations)}/7)")
            
            # Generate the summary report via the logger
            self.agent.logger.generate_summary_report(self.agent.active_events)

    async def setup(self):
        # Start behaviors in the order specified in the README
        self.add_behaviour(self.SensorInitializationBehaviour())
        
        # Monitor every 5 seconds
        self.add_behaviour(self.EnvironmentMonitorBehaviour(period=5))
        
        # Report every 15 seconds
        self.add_behaviour(self.StatusReportBehaviour(period=15))

# Logic for starting the agent standalone if needed
async def main():
    env = DisasterEnvironment()
    logger = DisasterLogger()
    # Ensure you use your verified XMPP.jp credentials here
    agent = SensorAgent("erskine@xmpp.jp", "Dcit40307", env, logger)
    await agent.start(auto_register=False)
    
    # Run for a specific duration to observe behaviors
    await asyncio.sleep(60)
    await agent.stop()

if __name__ == "__main__":
    spade.run(main())