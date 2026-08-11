import { useState } from "react";
import {
  Plane,
  MapPin,
  CalendarDays,
  Wallet,
  Sparkles,
  Loader2,
  Save,
  Mic,
  MicOff,
} from "lucide-react";

import "./App.css";

const API_BASE_URL = "http://127.0.0.1:8000";

function App() {
  const [destination, setDestination] = useState("");
  const [days, setDays] = useState(5);
  const [budget, setBudget] = useState(100000);

  const [interests, setInterests] = useState(
    "food, traditional culture, temples"
  );

  const [travelStyle, setTravelStyle] = useState("comfortable");

  const [itinerary, setItinerary] = useState(null);

  const [loading, setLoading] = useState(false);

  const [error, setError] = useState("");

  const [saving, setSaving] = useState(false);

  const [saveMessage, setSaveMessage] = useState("");

  const [isListening, setIsListening] = useState(false);

  const [transcript, setTranscript] = useState("");

  const [parsingVoice, setParsingVoice] = useState(false);

  // ==========================================
  // GENERATE ITINERARY
  // ==========================================

  const generateItinerary = async () => {
    if (!destination.trim()) {
      setError("Please enter a destination.");
      return;
    }

    setLoading(true);
    setError("");
    setSaveMessage("");
    setItinerary(null);

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/itinerary`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            destination: destination.trim(),
            days: Number(days),
            budget: Number(budget),
            interests: interests
              .split(",")
              .map((item) => item.trim())
              .filter(Boolean),
            travel_style: travelStyle,
          }),
        }
      );

      if (!response.ok) {
        const errorText = await response.text();

        throw new Error(
          `Failed to generate itinerary. Server returned ${response.status}. ${errorText}`
        );
      }

      const data = await response.json();

      setItinerary(data);
    } catch (err) {
      console.error("Generate itinerary error:", err);

      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  // ==========================================
  // SAVE TRIP TO FIREBASE
  // ==========================================

  const saveTrip = async () => {
    if (!itinerary) {
      setError("Generate an itinerary before saving.");
      return;
    }

    setSaving(true);
    setSaveMessage("");
    setError("");

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/trips`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            customer_name: "Mr. X",
            itinerary: itinerary,
          }),
        }
      );

      if (!response.ok) {
        const errorText = await response.text();

        throw new Error(
          `Failed to save trip. Server returned ${response.status}. ${errorText}`
        );
      }

      const data = await response.json();

      setSaveMessage(
        `Trip saved successfully. Trip ID: ${data.trip_id}`
      );
    } catch (err) {
      console.error("Save trip error:", err);

      setError(err.message);
    } finally {
      setSaving(false);
    }
  };

  // ==========================================
  // PARSE VOICE REQUEST WITH GEMINI
  // ==========================================

  const parseVoiceRequest = async (text) => {
    setParsingVoice(true);
    setError("");

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/voice/parse`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            transcript: text,
          }),
        }
      );

      if (!response.ok) {
        const errorText = await response.text();

        throw new Error(
          `AI could not understand the travel request. Server returned ${response.status}. ${errorText}`
        );
      }

      const data = await response.json();

      console.log("Parsed travel request:", data);

      // Destination
      if (
        data.destination &&
        String(data.destination).trim()
      ) {
        setDestination(
          String(data.destination).trim()
        );
      }

      // Number of days
      if (
        data.days !== undefined &&
        Number(data.days) > 0
      ) {
        setDays(Number(data.days));
      }

      // Budget
      if (
        data.budget !== undefined &&
        Number(data.budget) > 0
      ) {
        setBudget(Number(data.budget));
      }

      // Interests
      if (
        Array.isArray(data.interests) &&
        data.interests.length > 0
      ) {
        setInterests(
          data.interests
            .map((item) => String(item).trim())
            .filter(Boolean)
            .join(", ")
        );
      }

      // Travel style
      if (
        data.travel_style &&
        ["budget", "comfortable", "luxury"].includes(
          data.travel_style
        )
      ) {
        setTravelStyle(data.travel_style);
      }

      return data;
    } catch (err) {
      console.error("Voice parsing error:", err);

      setError(err.message);

      return null;
    } finally {
      setParsingVoice(false);
    }
  };

  // ==========================================
  // VOICE RECOGNITION
  // ==========================================

  const toggleVoice = () => {
    const SpeechRecognition =
      window.SpeechRecognition ||
      window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
      setError(
        "Speech recognition is not supported in this browser. Please use Google Chrome."
      );

      return;
    }

    if (isListening) {
      setIsListening(false);
      return;
    }

    const recognition = new SpeechRecognition();

    recognition.lang = "en-US";

    recognition.continuous = false;

    recognition.interimResults = false;

    recognition.onstart = () => {
      setIsListening(true);

      setTranscript("");

      setError("");

      setSaveMessage("");
    };

    recognition.onresult = async (event) => {
      const text =
        event.results[0][0].transcript;

      console.log("Voice transcript:", text);

      setTranscript(text);

      await parseVoiceRequest(text);
    };

    recognition.onerror = (event) => {
      console.error(
        "Speech recognition error:",
        event.error
      );

      setError(
        `Voice recognition error: ${event.error}`
      );

      setIsListening(false);
    };

    recognition.onend = () => {
      setIsListening(false);
    };

    recognition.start();
  };

  // ==========================================
  // UI
  // ==========================================

  return (
    <div className="app">

      {/* ======================================
          NAVBAR
      ====================================== */}

      <header className="navbar">

        <div className="brand">

          <div className="brand-icon">
            <Plane size={22} />
          </div>

          <div>
            <h2>TravelAI</h2>

            <span>
              AI Travel Concierge
            </span>
          </div>

        </div>

        <div className="status">

          <span className="status-dot"></span>

          AI Concierge Online

        </div>

      </header>


      <main>

        {/* ======================================
            HERO
        ====================================== */}

        <section className="hero">

          <div className="hero-content">

            <div className="badge">

              <Sparkles size={16} />

              Powered by Gemini AI

            </div>

            <h1>

              Plan your next

              <span>
                unforgettable journey.
              </span>

            </h1>

            <p>

              Tell us where you want to go,
              what you love, and your budget.
              Our AI concierge will create
              a personalized travel experience
              for you.

            </p>

          </div>

        </section>


        {/* ======================================
            VOICE CONCIERGE
        ====================================== */}

        <section className="voice-section">

          <div className="voice-content">

            <div className="voice-badge">

              <Sparkles size={16} />

              AI Voice Concierge

            </div>

            <h2>
              Talk to your travel assistant
            </h2>

            <p>

              Tell me where you want to go,
              how long you're staying, and
              what kind of experience you're
              looking for.

            </p>


            <button
              className={`voice-button ${
                isListening ? "listening" : ""
              }`}
              onClick={toggleVoice}
              disabled={parsingVoice}
            >

              {isListening ? (

                <>

                  <MicOff size={28} />

                  Listening...

                </>

              ) : parsingVoice ? (

                <>

                  <Loader2
                    className="spin"
                    size={28}
                  />

                  Understanding...

                </>

              ) : (

                <>

                  <Mic size={28} />

                  Start Talking

                </>

              )}

            </button>


            {isListening && (

              <div className="voice-status">

                <span className="pulse"></span>

                I'm listening...

              </div>

            )}


            {parsingVoice && (

              <div className="voice-status">

                <Loader2
                  className="spin"
                  size={16}
                />

                Understanding your trip...

              </div>

            )}


            {transcript && (

              <div className="transcript">

                <span>
                  You said:
                </span>

                <p>
                  "{transcript}"
                </p>

              </div>

            )}

          </div>

        </section>


        {/* ======================================
            TRIP PLANNER
        ====================================== */}

        <section className="planner">

          <div className="planner-header">

            <h2>
              Create your trip
            </h2>

            <p>
              Customize your preferences and
              let AI handle the planning.
            </p>

          </div>


          <div className="form-grid">

            {/* DESTINATION */}

            <div className="field">

              <label>

                <MapPin size={17} />

                Destination

              </label>

              <input
                type="text"
                placeholder="e.g. Kyoto"
                value={destination}
                onChange={(e) =>
                  setDestination(e.target.value)
                }
              />

            </div>


            {/* DAYS */}

            <div className="field">

              <label>

                <CalendarDays size={17} />

                Days

              </label>

              <input
                type="number"
                min="1"
                max="30"
                value={days}
                onChange={(e) =>
                  setDays(e.target.value)
                }
              />

            </div>


            {/* BUDGET */}

            <div className="field">

              <label>

                <Wallet size={17} />

                Budget (₹)

              </label>

              <input
                type="number"
                min="1"
                value={budget}
                onChange={(e) =>
                  setBudget(e.target.value)
                }
              />

            </div>


            {/* TRAVEL STYLE */}

            <div className="field">

              <label>
                Travel style
              </label>

              <select
                value={travelStyle}
                onChange={(e) =>
                  setTravelStyle(e.target.value)
                }
              >

                <option value="budget">
                  Budget
                </option>

                <option value="comfortable">
                  Comfortable
                </option>

                <option value="luxury">
                  Luxury
                </option>

              </select>

            </div>


            {/* INTERESTS */}

            <div className="field full-width">

              <label>
                Interests
              </label>

              <input
                type="text"
                placeholder="food, culture, temples, shopping"
                value={interests}
                onChange={(e) =>
                  setInterests(e.target.value)
                }
              />

              <small>
                Separate interests with commas.
              </small>

            </div>

          </div>


          {/* GENERATE BUTTON */}

          <button
            className="generate-button"
            onClick={generateItinerary}
            disabled={
              loading ||
              !destination.trim()
            }
          >

            {loading ? (

              <>

                <Loader2
                  className="spin"
                  size={20}
                />

                Creating your itinerary...

              </>

            ) : (

              <>

                <Sparkles size={20} />

                Generate AI Itinerary

              </>

            )}

          </button>


          {/* ERROR */}

          {error && (

            <div className="error">

              {error}

            </div>

          )}

        </section>


        {/* ======================================
            GENERATED RESULTS
        ====================================== */}

        {itinerary && (

          <section className="results">

            {/* RESULT HEADER */}

            <div className="results-header">

              <div>

                <span className="eyebrow">
                  YOUR AI-GENERATED TRIP
                </span>

                <h2>
                  {itinerary.destination}
                </h2>

                <p>
                  {itinerary.summary}
                </p>

              </div>


              <div className="total-cost">

                <span>
                  Estimated trip cost
                </span>

                <strong>

                  ₹
                  {Number(
                    itinerary.estimated_total_cost
                  ).toLocaleString("en-IN")}

                </strong>

              </div>

            </div>


            {/* DAILY ITINERARY */}

            <div className="days">

              {Array.isArray(itinerary.days) &&
                itinerary.days.map((day) => (

                  <article
                    className="day-card"
                    key={day.day}
                  >

                    <div className="day-number">

                      DAY {day.day}

                    </div>

                    <h3>
                      {day.title}
                    </h3>

                    <ul>

                      {Array.isArray(
                        day.activities
                      ) &&
                        day.activities.map(
                          (activity, index) => (

                            <li key={index}>
                              {activity}
                            </li>

                          )
                        )}

                    </ul>

                    <div className="day-cost">

                      Estimated cost:

                      <strong>

                        ₹
                        {Number(
                          day.estimated_cost
                        ).toLocaleString(
                          "en-IN"
                        )}

                      </strong>

                    </div>

                  </article>

                ))}

            </div>


            {/* ==================================
                SAVE TRIP
            ================================== */}

            <div className="save-section">

              <button
                className="save-button"
                onClick={saveTrip}
                disabled={saving}
              >

                {saving ? (

                  <>

                    <Loader2
                      className="spin"
                      size={20}
                    />

                    Saving trip...

                  </>

                ) : (

                  <>

                    <Save size={20} />

                    Save This Trip

                  </>

                )}

              </button>


              {saveMessage && (

                <div className="save-success">

                  {saveMessage}

                </div>

              )}

            </div>


            {/* ==================================
                TRAVEL TIPS
            ================================== */}

            <div className="tips">

              <h3>
                Travel tips
              </h3>

              <ul>

                {Array.isArray(itinerary.tips) &&
                  itinerary.tips.map(
                    (tip, index) => (

                      <li key={index}>
                        {tip}
                      </li>

                    )
                  )}

              </ul>

            </div>

          </section>

        )}

      </main>

    </div>
  );
}

export default App;