# chatbot_dash_dmc/app.py

import dash
from dash import Dash,html, Output, Input, State, ctx, dcc, callback, _dash_renderer, clientside_callback
import dash_mantine_components as dmc
from dash_iconify import DashIconify
_dash_renderer._set_react_version("18.2.0")

app = Dash(
    __name__,
    title= "Chatbot Dashboard",
    external_stylesheets=dmc.styles.ALL
)
logo = "https://github.com/user-attachments/assets/c1ff143b-4365-4fd1-880f-3e97aab5c302"
# Layout
def layout():
    theme_toggle = dmc.ActionIcon(
        [
            dmc.Paper(
                DashIconify(icon="radix-icons:sun", width=25), 
                darkHidden=True
            ),
            dmc.Paper(
                DashIconify(
                    icon="radix-icons:moon", 
                    width=25,
                    style={
                        "color":"var(--mantine-color-gray-5)"
                    }
                ), 
                lightHidden=True
            ),
        ],
        variant="transparent",
        color="yellow",
        id="color-scheme-toggle",
        size="lg",
    )
    theme = {
        "colorScheme": "light",
        "primaryColor": "blue",
        "colors": {
            "blue": [
                "#e7f5ff", "#d0ebff", "#a5d8ff", "#74c0fc", "#4dabf7",
                "#339af0", "#228be6", "#1c7ed6", "#1971c2", "#1864ab"
            ],
            "gray": [
                "#f8f9fa", "#f1f3f5", "#e9ecef", "#dee2e6", "#ced4da",
                "#adb5bd", "#868e96", "#495057", "#343a40", "#212529"
            ],
            "green": [
                "#ebfbee", "#d3f9d8", "#b2f2bb", "#8ce99a", "#69db7c",
                "#51cf66", "#40c057", "#37b24d", "#2f9e44", "#2b8a3e"
            ],
            "yellow": [
                "#fff9db", "#fff3bf", "#ffec99", "#ffe066", "#ffd43b",
                "#fcc419", "#fab005", "#f59f00", "#f08c00", "#e67700"
            ],
            "cyan": [
                "#e3fafc", "#c5f6fa", "#99e9f2", "#66d9e8", "#3bc9db",
                "#22b8cf", "#15aabf", "#1098ad", "#0c8599", "#0b7285"
            ],
            "teal": [
                "#e6fcf5", "#c3fae8", "#96f2d7", "#63e6be", "#38d9a9",
                "#20c997", "#12b886", "#0ca678", "#099268", "#087f5b"
            ]
        }
    }

    layout = dmc.MantineProvider(
        theme=theme,
        children=[
            dmc.AppShell(
                [
                    dmc.AppShellHeader(
                        [
                            dmc.Group(
                                [     
                                    # Left side
                                    dmc.Group(
                                        [
                                            dmc.Avatar(
                                                "CN",
                                                color="var(--mantine-color-cyan-4)",
                                                style={
                                                    "marginLeft":"10px"
                                                }
                                            ),
                                            dmc.Title(
                                                "Software Develop",
                                                style={
                                                    "fontSize":"1.1rem",
                                                    "color":"var(--mantine-color-blue-6)"
                                                }
                                            )
                                        ],
                                    ),
                                    # Right Side
                                    dmc.Group(
                                        [
                                            dmc.Anchor("Home",href="#home",underline=False,style={"color":"var(--mantine-color-blue-6)"}),
                                            dmc.Anchor("Works",href="works",underline=False,style={"color":"var(--mantine-color-blue-6)"}),
                                            dmc.Anchor("Contact",href="contact",underline=False,style={"color":"var(--mantine-color-blue-6)"}),
                                            theme_toggle
                                        ],
                                        style={
                                            "marginRight":"10px"
                                        }
                                    )  
                                ],
                                justify="space-between",
                                style={
                                    "height":"100%"
                                }
                            ),
                        ],
                    ),
                    dcc.Store(id="theme-dummy-store"),
                    dmc.AppShellMain(
                        [
                            dmc.Container(
                                [
                                    dmc.SimpleGrid(
                                        [
                                            dmc.Grid(
                                                [
                                                    dmc.Stack(
                                                        [
                                                            dmc.Title(
                                                                "Van Chung Nguyen", 
                                                                style={
                                                                    "marginTop":"1rem"
                                                                }
                                                            ),
                                                            dmc.Text(
                                                                "Hej!", 
                                                                size="xl",
                                                                style={
                                                                    "marginBottom":"1rem"
                                                                }
                                                            )
                                                        ]
                                                    ),
                                                    dmc.Text(
                                                        "Mitt namn är Chung och jag är 34 år gammal. "
                                                        "Jag arbetar som mjukvaruutvecklare och har haft ett stort intresse för teknik och problemlösning sedan jag började min resa inom programmering för två år sedan. "
                                                        "Jag påbörjade min karriär genom en utbildning inom systemutveckling ett val som visade sig bli både min passion och mitt framtida yrke. \n\n"
                                                        "Just nu arbetar jag som systemutvecklare på ett företag i Helsingborg. Min roll innebär att jag utvecklar system och användargränssnitt för olika typer av lösningar. "
                                                        "Jag har också ett stort intresse för frontendutveckling och tycker om att kombinera teknik med design för att skapa användarvänliga upplevelser. \n\n"
                                                        "Scrolla gärna ner för att läsa mer om mina färdigheter"
                                                    ),
                                                    dmc.Button(
                                                        "Download CV",
                                                        leftSection=DashIconify(icon="line-md:download-loop", width=24,height=24),
                                                        variant="gradient",
                                                        gradient={"from": "blue", "to": "cyan"},
                                                        fullWidth=True,
                                                        style={
                                                            "marginTop":"1.5rem"
                                                        }
                                                    )
                                                ]
                                            ),
                                            dmc.Image(
                                                src="assets/test_asian_human.png",
                                                radius="lg"
                                            ),
                                        ],
                                        cols=2
                                    )
                                ]
                            ),
                            dmc.Container(
                                fluid=True,
                                style={
                                    "backgroundColor": "#1A1B1E",
                                    "borderRadius": "20px",
                                    "padding": "3rem",
                                    "marginTop": "2rem",
                                    "display": "flex",
                                    "alignItems": "center",
                                    "justifyContent": "space-between",
                                    "color": "white"
                                },
                                children=[
                                    # Vänster sektion: Text och knapp
                                    dmc.Stack(
                                        [
                                            dmc.Text("Hej, jag är Chung"),
                                            dmc.Title("JAG ÄR SYSTEMUTVECKLARE", order=1, style={"fontSize": "2.5rem"}),
                                            dmc.Text(
                                                "Jag bygger webblösningar med fokus på både funktion och användarupplevelse. "
                                                "Just nu jobbar jag med Python och Dash för att skapa moderna appar.",
                                                size="md",
                                                style={"maxWidth": "500px", "opacity": 0.8}
                                            ),
                                            dmc.Button(
                                                "Download CV",
                                                leftSection=DashIconify(icon="mdi:download", width=20),
                                                variant="outline",
                                                color="gray",
                                                size="md",
                                                radius="xl",
                                                style={"width": "180px", "marginTop": "1rem"}
                                            )
                                        ],
                                        style={"maxWidth": "50%"}
                                    ),

                                    # Höger sektion: Bild
                                    dmc.Image(
                                        src="assets/test_asian_human.png",  # <-- använd din egen bild här
                                        radius="lg",
                                        style={
                                            "objectFit": "cover",
                                            "borderRadius": "20px",
                                            "boxShadow": "0 0 20px rgba(0, 0, 0, 0.3)"
                                        }
                                    )
                                ]
                            ),
                            dmc.Container("My skill with icon"),
                        ]
                    ),
                    dmc.AppShellFooter("Fotter")
                ],
                header={"height": 80},
                padding="md",
                id="my-porfilo-app",
            )
        ],
    )
    return layout
    
app.layout = layout()
    
# Store chat history in memory
chat_history = []

def simple_bot_reply(user_text):
    """A very simple rule-based bot reply."""
    if "hello" in user_text.lower():
        return "Hello there! How can I help you today?"
    elif "bye" in user_text.lower():
        return "Goodbye! Have a great day!"
    else:
        return "I'm just a simple bot. Try saying 'hello' or 'bye'."

clientside_callback(
    """
    (n) => {
        document.documentElement.setAttribute(
            'data-mantine-color-scheme',
            (n % 2) ? 'dark' : 'light'
        );
        return window.dash_clientside.no_update;
    }
    """,
    Output("theme-dummy-store", "data"),
    Input("color-scheme-toggle", "n_clicks"),
    prevent_initial_call=True
)


if __name__ == '__main__':
    app.run(debug=True)
