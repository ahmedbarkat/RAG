from agent_prompts import plan_prompt, research_prompt, write_prompt, review_prompt
from llm_service import ask_ai

class ContentTeam:
    def __init__(self, content_type, audience, tone, topic, resources):
        self.content_type = content_type
        self.audience = audience
        self.tone = tone
        self.topic = topic
        self.resources = resources
        self.state = {
            "plan": None,
            "resources_analysis": None,
            "write": None,
            "review": None,
            "content_type":self.content_type,
            "audience":self.audience,
            "tone":self.tone,
            "topic":self.topic,
            "resources":self.resources,
            "steps":[]
        }
    def log_step(self, agent_name, details):
        self.state["steps"].append({"agent":agent_name,"details":details})
    def call_llm(self,agent_name, prompt):
        messages = [{"role":"system", "content":f"""You are a helpful  {agent_name} from carful content team agent.
                      dont not invent informations.
                      use only provided insormations"""},
                      {"role":"user","content":prompt}]
        response = ask_ai(messages=messages)
        self.log_step("Agent Planner", f"plan: {self.state['plan']}   ")      
        return response

    def plan(self):
        plan_prompt_text = plan_prompt(topic=self.topic,content_type=self.content_type,audience=self.audience,trone=self.tone)
        plan_response = self.call_llm(agent_name="Agent Planner", prompt=plan_prompt_text)
        self.state["plan"] = plan_response

    def analysis(self, plan):
        analysis_prompt_text = research_prompt(plan=plan,resources=self.resources, topic=self.topic)
        analysis_response = self.call_llm(agent_name="Agent Analysis", prompt=analysis_prompt_text)
        self.state['resources_analysis'] = analysis_response
        self.log_step("Agent Analysis", f"Analysis  of resources: {self.state['resources_analysis']}    ")
        return analysis_response

    def write(self, plan, analysis):
        write_prompt_text = review_prompt( plan=self.state["plan"],
                                          resources_analysis= self.state["resources_analysis"],content_type=self.content_type, 
                                          audience=self.audience, topic=self.topic,draft=analysis, tone=self.tone, resources=self.resources)
        write_response = self.call_llm(agent_name=" Agent Writer", prompt=write_prompt_text)
        self.log_step("Agent Writer", f"Write   : {self.state['write']}   ")
        self.state["draft"] = write_response
        return write_response

    def run(self):
        plan = self.plan()
        analysis = self.analysis(plan)
        write = self.write(plan,analysis)
        return print(self.state)



if __name__ == "__main__":
    team_content = ContentTeam(topic="How to make   a pizza", content_type="Blog post", audience="Tech enthusiasts", 
                               tone="Informative and engaging with a touch of humor."
                               , resources=[{"url ":"https://www.pizzahut.com/",   
                                             "content":"Pizza Hut is the world's largest pizza restaurant chain,"
                                             " offering a wide variety of pizza   flavors and toppings."}],
                                                
                                )
    team_content.run()


    