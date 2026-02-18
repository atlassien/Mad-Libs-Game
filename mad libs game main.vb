import gradio as gr
def generate_story1(name, song, location, boys, drinkname, snacks):
    story = f'''
    One day, me and my friend {name} decided to sing a {song} song in {location}.
    Me and my boys {boys}.

    We drank {drinkname} and also ate some {snacks}.

    We really enjoyed it! We are looking forward to going again and enjoying.'''
    return story

def generate_story2(creating, problems, app, track, running):
    story = f'''
    Our startup is focused on {creating} new solutions to everyday {problems}.
    For example, we built an {app} that helps small businesses {track}
    their inventory and avoid {running} out of stock.
    It was truly an unforgettable experience!'''
    return story
with gr.Blocks() as demo:
    gr.Markdown("# Mad Libs Game")
    with gr.Tab("A Memorable Day"):
        name = gr.Textbox(label="Name")
        song = gr.Textbox(label="Enter a Song")
        location = gr.Textbox(label="Enter a Location")
        boys = gr.Textbox(label="Enter the Name of a Boy")
        drinkname = gr.Textbox(label="Enter the Name of a Drink")
        snacks = gr.Textbox(label="Enter the Name of a Snack")
        btn1 = gr.Button("Generate Story")
        output1 = gr.Textbox(label="Generated Story")


        btn1.click(generate_story1, inputs=[name, song, location, boys, drinkname, snacks], outputs=output1)
    with gr.Tab("Ambitions"):
        creating = gr.Textbox(label="Enter a Company")
        problems = gr.Textbox(label="Enter a Problem")
        app = gr.Textbox(label="Enter an App")
        track = gr.Textbox(label="Enter an Activity")
        running = gr.Textbox(label="Enter a Challenge")
        btn2 = gr.Button("Generate Story")
        output2 = gr.Textbox(label="Generated Story")


        btn2.click(generate_story2, inputs=[creating, problems, app, track, running], outputs=output2)


demo.launch()
