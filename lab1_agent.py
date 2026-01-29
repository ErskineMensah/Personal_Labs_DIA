import spade
import asyncio

# Define the Basic Agent class for the Disaster Response system 
class BasicAgent(spade.agent.Agent):
    
    async def setup(self):
        # Display the agent's JID and status upon activation 
        print(f"Agent {self.jid} is online.")
        print("Status: Environment and Platform Setup Complete.")

async def main():
    # XMPP.jp credentials
    jid = "erskine@xmpp.jp" 
    password = "Dcit40307"

    # Initialization of the agent 
    agent = BasicAgent(jid, password)

    # Start the agent; verify_security=False handles public XMPP certificates
    await agent.start(auto_register=False)
    
    # Allow time for the setup message to print in the terminal 
    await asyncio.sleep(2)
    
    # Cleanly stop the agent
    await agent.stop()

if __name__ == "__main__":
    spade.run(main())