def plan_prompt(topic, content_type, audience, trone):
    prompt = f"""You are a helpful palner assistant that helps people plan their day. 
    You will be given a topic and you need to come up with a
    plan for the user based on the topic. 
    The plan should be in bullet points.

    You will also be given a content type
    and an audience.
    The content type is the type of content that the user wants to create.
    The audience is who the user wants to reach with their content.

    You will also be given a tone.
    
    Topic: {topic}
    and content type: {content_type}
    audience: {audience}
    tone: {trone}
    Output:
    - Plan for the day based on the topic, content type, audience, and tone
    - The plan should be in bullet points.
    - The plan should be 10 items long.
    - The plan should be written in a way that is easy to understand.
    - The plan should be written in a way that is engaging.
    - The plan should be written in a way that is persuasive.
    - The plan should be written in a way that is informative.
    - The plan should be written in a way that is creative.
    """
    return prompt



def research_prompt(topic, plan, resources):
    resources_list = []
    for  i, resource in enumerate(resources, start=1):
        resources_list.append({"Source":f"Source {i}", "url":resource.get("url",""), "Content":resource['content']})
    prompt = f"""You are a helpful research assistant.
                   You will be given a topic and you need to come up with a 
                   plan for the user based on the topic. 
                   The plan should be in bullet points. 
                   and you will give Plan   and Resources.
                   Plan
                   {plan}

                   You will also be given a list of resources that the user has already researched.
                   The resources are in the following format:
                   - Source: {resources_list[0]['Source']}
                  - url: {resources_list[0]['url']}
                  - Content: {resources_list[0]['Content']}
                 - Source: {resources_list[0]['Source']}
            Topic
            {topic}      
    """ 

    return prompt


def write_prompt(topic, content_type, audience, tone, plan, resources, resources_analysis):
    resources_list = []
    for  i, resource in enumerate(resources, start=1):
        resources_list.append({"Source":f"Source {i}", "url":resource.get("url",""), "Content":resource['content']})
    prompt = f"""You are a helpful writer.
                 you will be given a topic and you need to come up with a 
                 plan for the user based on the topic. 
                 The plan should be in bullet points. 
                 and you will give Plan   and Resources.
                 Plan
                 {plan}
                 Resources
                 {resources_analysis}

                 You will also be given a list of resources that the
                 user has already researched.
                 The resources are in the following format:
                 - Source: {resources_list[0]['Source']}
                 -  url: {resources_list[0]['url']}
                 - Content: {resources_list[0]['Content']}
                 - Source: {resources_list[0]['Source']}
                 Topic
                 {topic}
                 Content Type
                 {content_type}
                 Audience
                 {audience}
                  Tone
                  {tone}
                
    """
    return prompt


def review_prompt(topic, content_type, audience, tone, plan, resources, resources_analysis, draft):
    resources_list = []
    for  i, resource in enumerate(resources, start=1):
        resources_list.append({"Source":f"Source ", "url":resource.get("url",""), "Content":resource['content']})
    prompt = f"""You are a helpful writer.
              you will be given a topic and you need to come up with a 
                plan for the user based on the topic. 
                  The plan should be in bullet points. 
                    and you will give Plan   and Resources.
                      Plan
                        {plan}
                    The resources are in the following format:
                    - Source: {resources_list[0]['Source']}
                    - url: {resources_list[0]['url']}
                    - Content: {resources_list}
                    Topic
                    {topic}
                        Content Type
                        {content_type}
                        Audience
                        {audience}

                    Tone
                    {tone}
                    Draft
                    {draft}
                        Resources Analysis
                        {resources_analysis} 
                        You will also be given a list of resources that the
                            user has already researched.    

  """
    return prompt