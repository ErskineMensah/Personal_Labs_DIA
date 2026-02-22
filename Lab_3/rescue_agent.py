import spade
from spade.behaviour import FSMBehaviour, State
import asyncio
import random
from disaster_events import get_disaster_triggers

# State Names
STATE_IDLE = "STATE_IDLE"
STATE_RESPOND_FIRE = "STATE_RESPOND_FIRE"
STATE_RESPOND_FLOOD = "STATE_RESPOND_FLOOD"

class RescueFSM(FSMBehaviour):
    async def on_start(self):
        print(f"[{self.agent.jid}] FSM initialized. Goal: Emergency Response Management.")

class IdleState(State):
    async def run(self):
        print(f"--- [Agent status] Monitoring Zone: Agent is STANDBY ---")
        
        # Internal Event: System Health Check
        battery = random.randint(70, 100)
        print(f"[{self.agent.jid}] Internal check: Battery {battery}% | Comms: OK.")
        
        # External Event: Detect disasters
        readings = self.agent.environment.get_readings("Active Zone")
        triggers = get_disaster_triggers(readings)
        
        await asyncio.sleep(2) 

        # Shuffle to ensure random priority if multiple disasters occur
        random.shuffle(triggers)

        if "TRIGGER_FIRE" in triggers:
            self.set_next_state(STATE_RESPOND_FIRE)
        elif "TRIGGER_FLOOD" in triggers:
            self.set_next_state(STATE_RESPOND_FLOOD)
        else:
            self.set_next_state(STATE_IDLE)

class RespondFireState(State):
    async def run(self):
        # Specific Instances for Fire Outbreaks without the "Instance" suffix
        scenario = random.choice(["Residential", "Electrical", "Industrial"])
        print(f"\n🚨 [GOAL] EMERGENCY: FIRE MITIGATION ({scenario}) 🚨")
        
        if scenario == "Residential":
            print(f"[{self.agent.jid}] Internal Check: Occupancy sensors detect persons in building.")
            print(f"[{self.agent.jid}] Action: Deploying rescue ladder and ventilation fans.")
            print(f"[{self.agent.jid}] Event status: Evacuation in progress.")
            await asyncio.sleep(2)
            print(f"[{self.agent.jid}] Agent status: Human safety secured. Returning to IDLE.")
            
        elif scenario == "Electrical":
            print(f"[{self.agent.jid}] Internal Check: High-voltage surge detected in Sector B.")
            print(f"[{self.agent.jid}] Action: Shutting down local power grid and deploying CO2 canisters.")
            print(f"[{self.agent.jid}] Event status: Fire contained; preventing secondary ignition.")
            await asyncio.sleep(2)
            print(f"[{self.agent.jid}] Agent status: Electrical hazard neutralized. Returning to IDLE.")

        else: # Industrial
            print(f"[{self.agent.jid}] Internal Check: Chemical storage proximity detected.")
            print(f"[{self.agent.jid}] Action: Applying specialized foam suppressant to prevent explosion.")
            print(f"[{self.agent.jid}] Event status: Perimeter stabilized.")
            await asyncio.sleep(2)
            print(f"[{self.agent.jid}] Agent status: Industrial threat mitigated. Returning to IDLE.")

        print("")
        self.set_next_state(STATE_IDLE)

class RespondFloodState(State):
    async def run(self):
        # Specific Instances for Floods without the "Instance" suffix
        scenario = random.choice(["River Overflow", "Flash Flood", "Dam Breach"])
        print(f"\n🌊 [GOAL] EMERGENCY: FLOOD MITIGATION ({scenario}) 🌊")
        
        if scenario == "River Overflow":
            print(f"[{self.agent.jid}] Internal Check: Upstream sensor confirms rising crest.")
            print(f"[{self.agent.jid}] Action: Deploying automated sandbag barriers and rising flood walls.")
            print(f"[{self.agent.jid}] Event status: Water recession confirmed. Perimeter stabilized.")
            await asyncio.sleep(2)
            print(f"[{self.agent.jid}] Agent status: Flood defense successful. Returning to IDLE.")

        elif scenario == "Flash Flood":
            print(f"[{self.agent.jid}] Internal Check: Urban drainage capacity at 100%.")
            print(f"[{self.agent.jid}] Action: Activating high-capacity water pumps.")
            print(f"[{self.agent.jid}] Event status: Street level water decreasing.")
            await asyncio.sleep(2)
            print(f"[{self.agent.jid}] Agent status: Immediate threat mitigated. Returning to IDLE.")

        else: # Dam Breach
            print(f"[{self.agent.jid}] Internal Check: Critical structural failure in sector 4 spillway.")
            print(f"[{self.agent.jid}] Action: Executing mass alert system and opening secondary diversion channels.")
            print(f"[{self.agent.jid}] Event status: Water diverted to uninhabited zones.")
            await asyncio.sleep(2)
            print(f"[{self.agent.jid}] Agent status: Emergency diversion complete. Returning to IDLE.")

        print("")
        self.set_next_state(STATE_IDLE)

class RescueAgent(spade.agent.Agent):
    def __init__(self, jid, password, environment):
        super().__init__(jid, password)
        self.environment = environment

    async def setup(self):
        fsm = RescueFSM()
        fsm.add_state(name=STATE_IDLE, state=IdleState(), initial=True)
        fsm.add_state(name=STATE_RESPOND_FIRE, state=RespondFireState())
        fsm.add_state(name=STATE_RESPOND_FLOOD, state=RespondFloodState())
        
        fsm.add_transition(source=STATE_IDLE, dest=STATE_RESPOND_FIRE)
        fsm.add_transition(source=STATE_IDLE, dest=STATE_RESPOND_FLOOD)
        fsm.add_transition(source=STATE_IDLE, dest=STATE_IDLE)
        fsm.add_transition(source=STATE_RESPOND_FIRE, dest=STATE_IDLE)
        fsm.add_transition(source=STATE_RESPOND_FLOOD, dest=STATE_IDLE)
        
        self.add_behaviour(fsm)