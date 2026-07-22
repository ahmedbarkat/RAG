from file_parse_service import parse_pdf, parse_docx, parse_words
from llm_service import ask_ai


def check_cv(file_path="Ahmed_Barakat_Samra_CV.pdf", job_description="not provided")-> str:
    """
    Checks the CV file and returns a response from the AI model.

    Args:
        file_path (str): The path to the CV file.       
    """    
 
    cv_content = ""
    if file_path.endswith(".pdf"):
        cv_content = parse_pdf(file_path)
    elif file_path.endswith(".docx"):
        cv_content = parse_docx(file_path)
    else:
        return "Unsupported file format. Please provide a PDF or DOCX file."


    
    system_instruction = (
            "You are a helpful, honest, and practical career coach. "
            "You help users improve resumes using only the information provided."
        )

        # 3. إعداد الـ User Prompt (المحتوى والطلب المحدد)
    user_prompt = f"""
    Please analyze the following CV and provide feedback on its content, structure, and overall impression.

    CV Content:
    {cv_content}

    Job Description:
    {job_description}

    Instructions:
    - Provide feedback in a structured format: Strengths, Areas for Improvement, and Actionable Suggestions.
    - If a job description is provided, analyze how well the CV aligns with it. Otherwise, evaluate against general industry standards.
    - Use bullet points or numbered lists where appropriate.
    """

 
    messages = [
        {"role": "system", "content": system_instruction},
        {"role": "user", "content": user_prompt}
    ]

    response = ask_ai(messages)
    print(f"Response from AI: {response}")
    return response 


if __name__ == "__main__":
    cv_file_path = "Ahmed_Barakat_Samra_CV.pdf"  # Replace with the actual path to your CV file
    feedback = check_cv(cv_file_path)
    print("AI Feedback on CV:")
    print(feedback)