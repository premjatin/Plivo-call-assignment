

# **Demo Multi-Level IVR (Plivo Voice API)**

This project demonstrates an outbound-call based multi-level IVR system using **Plivo’s Voice API** and **FastAPI**.
It showcases language selection, DTMF handling, audio playback, and call forwarding—just like a real customer-support IVR.

---

## **Features**

✔ Initiates an **outbound call** to any number
✔ Multi-level IVR
✔ **Level 1:**

* Press 1 → English
* Press 2 → Spanish

✔ **Level 2 (after language selection):**

* Press 1 → Play audio file (public MP3)
* Press 2 → Forward call to an associate (placeholder number)

✔ Handles wrong/invalid input
✔ Easily testable using ngrok

---

## **Tech Stack**

* **Python**
* **FastAPI**
* **Plivo Voice API**
* **plivoxml** for generating call flows
* **ngrok** for public URLs

---

## **Project Structure**

```
.
├── main.py        # FastAPI app with IVR logic
├── requirements.txt
└── README.md
```

---

## **Setup Instructions**

### **1. Clone the project**

```bash
git clone <repo-url>
cd <project-folder>
```

### **2. Install dependencies**

```bash
pip install -r requirements.txt
```

### **3. Set Plivo Credentials**

Update the following line inside `make_call()`:

```python
client = plivo.RestClient("AUTH_ID", "AUTH_TOKEN")
```

You can get these from your Plivo dashboard.

---

## **4. Run the FastAPI Server**

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

---

## **5. Expose Local Server Using ngrok**

```bash
ngrok http 8000
```

Copy the HTTPS URL
(example: `https://abcdef.ngrok-free.app`)

Update your callback URLs:

* `/multilevelivr/`
* `/multilevelivr/firstbranch/`
* `/multilevelivr/secondbranch/`

Example:

```
https://abcdef.ngrok-free.app/multilevelivr/
```

---

## **6. Testing the Outbound Call**

Hit this endpoint from browser or Postman:

```
GET /outbound/
```

The API will place a call to the number you configured.

---

# **Call Flow Explained**

## **1. Outbound Call**

`/outbound/` triggers Plivo to call the target number.
When the call is answered, Plivo hits:

```
/multilevelivr/
```

---

## **2. Level 1 – Language Menu**

Prompt:

* Press **1** → English
* Press **2** → Spanish

Input is captured using `GetInputElement` and posted to:

```
/multilevelivr/firstbranch/
```

---

## **3. Level 2 – Feature Menu**

Based on previous choice, caller hears:

* **Press 1** → Play audio
* **Press 2** → Forward call to associate

DTMF input is sent to:

```
/multilevelivr/secondbranch/
```

---

## **4. Audio Playback**

If user presses **1**, the system plays:

```
https://s3.amazonaws.com/plivocloud/Trumpet.mp3
```

---

## **5. Call Forwarding**

If user presses **2**, the call is forwarded to a placeholder number:

```
+919606502929
```

---

## **6. Graceful Error Handling**

* Invalid input → Repeats menu
* No input → Plays a message and ends call

---

# **Demo Video Requirements**

Record a short 3–5 min video showing:

1. Trigger an outbound call
2. Pick up the call
3. Press 1 or 2 in Level 1 (language selection)
4. Navigate Level 2
5. Demonstrate audio playback & call forwarding

---

# **Configuration Variables**

| Variable     | Description                 |
| ------------ | --------------------------- |
| `from_`      | Plivo rental number         |
| `to_`        | Target phone number to call |
| `AUTH_ID`    | Plivo Auth ID               |
| `AUTH_TOKEN` | Plivo Auth Token            |
| `answer_url` | Public ngrok URL to IVR     |

---




Just tell me.
