import plivo
from typing import Optional
from fastapi import FastAPI, Response, Request
from plivo import plivoxml

app = FastAPI()
WelcomeMessage = "Welcome to the demo. Select 1 for english. Select 2 for spanish. "
WrongInput = "Sorry, that's not a valid input"
NoInput = "Sorry, I didn't catch that. Please hang up and try again"
SecondBranch="To listen to an audio recording , press 1. To speak to a representative, press 2."

@app.get("/outbound/")
def make_call():
    client = plivo.RestClient('auth_token','auth_password')
    response = client.calls.create(
        from_='+918031274121',
        to_='+918861522044',
        answer_url='https://dinorah-unwidowed-karrie.ngrok-free.dev/multilevelivr/',
        answer_method='GET', )
    return response

@app.get("/inbound/")
def receive_call():
    response = (plivoxml.ResponseElement()
                .add(plivoxml.SpeakElement('Hello, you just received your first call')))
    return Response(response.to_string(), media_type="application/xml")

@app.get("/forward/")
def forward_call():
    response = plivoxml.ResponseElement() 
    response.add(
        plivoxml.DialElement().add(
            plivoxml.NumberElement('+918861522044')))
    return Response(response.to_string(), media_type="application/xml")

@app.get("/multilevelivr/")
async def ivr(request: Request):  
    element = plivoxml.ResponseElement()
    response = (
        element.add(
            plivoxml.GetInputElement()
            .set_action("https://dinorah-unwidowed-karrie.ngrok-free.dev/multilevelivr/firstbranch/")
            .set_method("POST")
            .set_input_type("dtmf")
            .set_digit_end_timeout(5)
            .set_redirect(True)
            .set_language("en-US")
            .add(plivoxml.SpeakElement(WelcomeMessage, voice="Polly.Salli", language="en-US"))
        )
        .add(plivoxml.SpeakElement(NoInput))
        .to_string(False)
    )
    print(response)
    return Response(response, media_type="text/xml")


@app.post("/multilevelivr/firstbranch/")
async def firstbranch(request: Request):
    form_data = await request.form()
    response = plivoxml.ResponseElement()
    digit = form_data.get("Digits")
    print("digit pressed: {digit}")
    if digit == "1":
        text = "You have selected English language"
        params = {"language": "en-GB"}
        response.add(plivoxml.SpeakElement(text, ** params))
        element = plivoxml.ResponseElement()
        response = (
            element.add(
                plivoxml.GetInputElement()
                .set_action("https://dinorah-unwidowed-karrie.ngrok-free.dev/multilevelivr/secondbranch/")
                .set_method("POST")
                .set_input_type("dtmf")
                .set_digit_end_timeout(5)
                .set_redirect(True)
                .set_language("en-US")
                .add(plivoxml.SpeakElement(SecondBranch, voice="Polly.Salli", language="en-US"))
                
            )
            .add(plivoxml.SpeakElement(NoInput))
            .to_string(False)
        )
        print(response)
        return Response(response, mimetype="text/xml")
    elif digit == "2":
        text = "You have selected Spanish language"
        params = {"language": "es-ES"}
        response.add(plivoxml.SpeakElement(text, ** params))
        element = plivoxml.ResponseElement()
        response = (
            element.add(
                plivoxml.GetInputElement()
                .set_action("https://dinorah-unwidowed-karrie.ngrok-free.dev/multilevelivr/secondbranch/")
                .set_method("POST")
                .set_input_type("dtmf")
                .set_digit_end_timeout(5)
                .set_redirect(False)
                .set_language("en-US")
                .add(plivoxml.SpeakElement(SecondBranch, voice="Polly.Salli", language="en-US"))
            )
            .add(plivoxml.SpeakElement(NoInput))
            .to_string(False)
        )
        print(response)
        return Response(response, mimetype="text/xml")
    else:
        response.add(plivoxml.SpeakElement(WrongInput))
        element = plivoxml.ResponseElement()
        response = (
            element.add(
                plivoxml.GetInputElement()
                .set_action("https://dinorah-unwidowed-karrie.ngrok-free.dev/multilevelivr/firstbranch/")
                .set_method("POST")
                .set_input_type("dtmf")
                .set_digit_end_timeout(5)
                .set_redirect(False)
                .add(plivoxml.SpeakElement(WelcomeMessage))
            )
            .add(plivoxml.SpeakElement(NoInput))
            .to_string(False)
        )
        return Response(response, mimetype="text/xml")
        

@app.post("/multilevelivr/secondbranch/")
async def secondbranch(request: Request):
    form_data = await request.form()
    response = plivoxml.ResponseElement()
    digit = form_data.get("Digits")
    from_number = form_data.get("From")
    print(f"digit pressed: {digit}")
    if digit == "1":
        response.add(
            plivoxml.PlayElement("https://s3.amazonaws.com/plivocloud/Trumpet.mp3")
        )
        print(response.to_string())
        return Response(str(response), mimetype="text/xml")
        
    elif digit == "2":
        response.add(
            plivoxml.DialElement(
            redirect=False,
            caller_id=from_number,
            ).add(plivoxml.NumberElement("+919606502929"))
        )
        print(response.to_string())
        return Response(str(response), mimetype="text/xml")
    else:
        response.add(plivoxml.SpeakElement(WrongInput))
        element = plivoxml.ResponseElement()
        response = (
            element.add(
                plivoxml.GetInputElement()
                .set_action("https://dinorah-unwidowed-karrie.ngrok-free.dev/multilevelivr/secondbranch")
                .set_method("POST")
                .set_input_type("dtmf")
                .set_digit_end_timeout(5)
                .set_redirect(False)
                .add(plivoxml.SpeakElement(SecondBranch))
            )
            .to_string(False)
        )
        return Response(response, mimetype="text/xml")
    