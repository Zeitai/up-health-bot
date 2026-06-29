from fastapi import FastAPI, Response, Query, Request

app = FastAPI(title="UP Swasthya AI Layer - Pitch Prototype")

# Put your exact 10-digit mobile number here (with country code, e.g., "+919876543210")
YOUR_MOBILE = "+918840242828"

# Put your friend's exact 10-digit mobile number here (with country code, e.g., "+919999999999")
FRIENDS_MOBILE = "+918528485927"

@app.api_route("/", methods=["GET", "POST"])
async def check_status():
    return {"status": "Sovereign Health Telephony Pipeline Active", "location_target": "Uttar Pradesh"}

# --- 1. CORE GATEWAY ROUTER ---
@app.api_route("/ivr/welcome", methods=["GET", "POST"])
async def ivr_welcome(request: Request):
    form_data = await request.form()
    caller_id = form_data.get("From", "")
    
    # IF YOUR FRIEND (THE DOCTOR) CALLS: Bypass the IVR and send him straight to the room
    if FRIENDS_MOBILE in caller_id:
        response_xml = """<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Say voice="Polly.Aditi" language="hi-IN">नमस्ते डॉक्टर साहब। आप उत्तर प्रदेश डिजिटल स्वास्थ्य लाइव डैशबोर्ड रूम से जुड़ रहे हैं।</Say>
            <Dial>
                <Conference startConferenceOnEnter="true" endConferenceOnExit="true">UP_Swasthya_Demo</Conference>
            </Dial>
        </Response>
        """
        return Response(content=response_xml, media_type="application/xml")
        
    # IF YOU (THE PATIENT) CALL: Play the standard government prototype pipeline
    response_xml = """<?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <Say voice="Polly.Aditi" language="hi-IN">उत्तर प्रदेश डिजिटल स्वास्थ्य सेवा में आपका स्वागत है।</Say>
        <Gather numDigits="1" action="/ivr/language-select" method="POST" timeout="8">
            <Say voice="Polly.Aditi" language="hi-IN">हिंदी के लिए एक दबाएं। For English, press two.</Say>
        </Gather>
        <Redirect method="POST">/ivr/welcome</Redirect>
    </Response>
    """
    return Response(content=response_xml, media_type="application/xml")

# --- 2. CAPTURE PINCODE ---
@app.api_route("/ivr/language-select", methods=["GET", "POST"])
async def language_select():
    response_xml = """<?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <Gather numDigits="6" action="/ivr/pincode-process" method="POST" timeout="12">
            <Say voice="Polly.Aditi" language="hi-IN">कृपया अपने क्षेत्र का छह अंकों का पिनकोड दर्ज करें।</Say>
        </Gather>
        <Redirect method="POST" action="/ivr/pincode-process"/>
    </Response>
    """
    return Response(content=response_xml, media_type="application/xml")

# --- 3. PROMPT FOR RECORDING ---
@app.api_route("/ivr/pincode-process", methods=["GET", "POST"])
async def pincode_process():
    response_xml = """<?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <Say voice="Polly.Aditi" language="hi-IN">आपका पिनकोड स्वीकृत कर लिया गया है। क्षेत्र, जौनपुर।</Say>
        <Say voice="Polly.Aditi" language="hi-IN">कृपया बीप की आवाज के बाद अपनी बीमारी या समस्या को संक्षेप में रिकॉर्ड करें।</Say>
        <Record action="/ivr/handle-recording" method="POST" maxLength="10" playBeep="true" timeout="4"/>
    </Response>
    """
    return Response(content=response_xml, media_type="application/xml")

# --- 4. JOIN PATIENT INTO THE CONFERENCE ROOM ---
@app.api_route("/ivr/handle-recording", methods=["GET", "POST"])
async def handle_recording():
    response_xml = """<?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <Say voice="Polly.Aditi" language="hi-IN">आपकी समस्या दर्ज कर ली गई है। हम आपको पेट दर्द की आपातकालीन स्थिति के लिए ऑन-ड्यूटी डॉक्टर से जोड़ रहे हैं, कृपया लाइन पर बने रहें।</Say>
        <Dial>
            <Conference startConferenceOnEnter="true" endConferenceOnExit="true">UP_Swasthya_Demo</Conference>
        </Dial>
    </Response>
    """
    return Response(content=response_xml, media_type="application/xml")