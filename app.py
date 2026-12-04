"""Interactive Gradio Mad Libs game."""

from __future__ import annotations

import gradio as gr

from stories import generate_ambitions, generate_memorable_day


def build_demo() -> gr.Blocks:
    with gr.Blocks(title="Mad Libs Game") as demo:
        gr.Markdown("# Mad Libs Game\nFill in the words and generate a story.")
        with gr.Tab("A Memorable Day"):
            name = gr.Textbox(label="Name")
            song = gr.Textbox(label="Song")
            location = gr.Textbox(label="Location")
            friend = gr.Textbox(label="Friend name")
            drink = gr.Textbox(label="Drink")
            snack = gr.Textbox(label="Snack")
            button = gr.Button("Generate story", variant="primary")
            output = gr.Textbox(label="Generated story", lines=6)
            button.click(
                generate_memorable_day,
                inputs=[name, song, location, friend, drink, snack],
                outputs=output,
            )
        with gr.Tab("Ambitions"):
            company = gr.Textbox(label="Company")
            problem = gr.Textbox(label="Problem")
            app_name = gr.Textbox(label="App")
            activity = gr.Textbox(label="Activity")
            challenge = gr.Textbox(label="Challenge")
            button = gr.Button("Generate story", variant="primary")
            output = gr.Textbox(label="Generated story", lines=6)
            button.click(
                generate_ambitions,
                inputs=[company, problem, app_name, activity, challenge],
                outputs=output,
            )
    return demo


if __name__ == "__main__":
    build_demo().launch()
