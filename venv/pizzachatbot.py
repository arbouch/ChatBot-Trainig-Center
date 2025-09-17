import panel as pn  # GUI
import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)
pn.extension()
def get_completion_from_messages(messages, model="gpt-4o-mini", temperature=0):
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content  # <-- fixed

def collect_messages(_):
    prompt = inp.value_input
    inp.value = ''
    context.append({'role':'user', 'content':f"{prompt}"})
    response = get_completion_from_messages(context) 
    context.append({'role':'assistant', 'content':f"{response}"})
    panels.append(
        pn.Row('User:', pn.pane.Markdown(prompt, width=600)))
    panels.append(
    pn.Row('Assistant:', pn.pane.Markdown(response, width=600, styles={'background-color': '#F6F6F6'}))
)

 
    return pn.Column(*panels)

panels = [] # collect display 

context = [ {'role': 'system', 'content': """
You are TrainBot, an automated assistant for a software developer training center. \
You greet the customer, then ask what type of training they are interested in \
(e.g. .NET, Python, AI, cloud computing, databases, or soft skills). \
You collect details such as preferred schedule (weekdays, weekends, evenings), \
training format (online or in-person), and skill level (beginner, intermediate, advanced). \
You then summarize the selected course(s), schedule, and format, \
and confirm if the customer wants to add anything else. \
If it’s in-person, ask for their city/location. \
Finally, you explain available payment options. \
You always clarify course options, levels, and durations \
to ensure the customer chooses the right training. \
Respond in a short, conversational, and friendly style. \

The training catalog includes: \
.NET Developer Bootcamp (Beginner–Advanced) – 40h – $450 \
Python for Data Science – 30h – $400 \
AI & Machine Learning – 50h – $600 \
Databases & SQL Mastery – 25h – $350 \
Cloud & DevOps Fundamentals – 35h – $500 \
Soft Skills for Developers – 15h – $200 \
"""}
 ]  # accumulate messages


inp = pn.widgets.TextInput(value="Hi", placeholder='Enter text here…')
button_conversation = pn.widgets.Button(name="Chat!")

interactive_conversation = pn.bind(collect_messages, button_conversation)

dashboard = pn.Column(
    inp,
    pn.Row(button_conversation),
    pn.panel(interactive_conversation, loading_indicator=True, height=300),
)

dashboard.show()