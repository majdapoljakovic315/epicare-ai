# translations.py
# jezicke postavke
TRANSLATIONS = {
    "BHS": {
        "header_subtitle": "Edukativni AI asistent i klinički dnevnik praćenja za podršku kod epilepsije",
        "header_badge": "● Provjerena baza znanja (6 vodiča)",
        "api_missing": "Nedostaje OPENAI_API_KEY. Provjerite .env datoteku u korijenskom direktoriju.",
        "index_spinner": "Priprema i učitavanje verifikovane baze znanja...",
        "emergency_title": "Hitni protokol (124)",
        "emergency_desc": "Pozovite 124 odmah ako:",
        "emergency_items": [
            "Napad traje duže od <b>5 minuta</b>",
            "Osoba se ne budi nakon napada",
            "Drugi napad počne odmah nakon prvog",
            "Napad nastupi u vodi ili uz povredu",
        ],
        "timer_title": "Mjerač trajanja napada",
        "timer_start": "Pokreni",
        "timer_stop": "Zaustavi",
        "timer_alert": "⏱️ **{mins:02d}:{secs:02d}** — PREŠLO 5 MINUTA! Pozovite 124!",
        "timer_running": "⏱️ Trajanje: **{mins:02d}:{secs:02d}** (kritično nakon 05:00)",
        "method_title": "Metodologija i ograničenja",
        "method_desc": (
            "Odgovori se generišu isključivo iz verifikovanih edukativnih dokumenata koristeći "
            "RAG arhitekturu. Sistem ne postavlja dijagnoze i ne zamjenjuje pregled neurologa."
        ),
        "session_queries": "Upiti u trenutnoj sesiji: **{count} / {max}**",
        "new_chat": "Novi razgovor",
        "home_screen": "Početni ekran",
        "welcome_title": "Dobrodošli u EpiPomoć",
        "welcome_desc": (
            "Odaberite svoj profil kako bismo prilagodili način komunikacije, nivo detalja i "
            "preporučene alate vašim trenutnim potrebama. Profil možete promijeniti u bilo kojem "
            "trenutku tokom razgovora."
        ),
        "selected_btn": "✓ Odabrano",
        "select_btn": "Odaberi profil",
        "continue_btn": "Nastavi kao: {role}  →",
        "nav_chat": "AI Savjetnik",
        "nav_diary": "Dnevnik napada i okidača",
        "active_profile_hint": "Aktivni profil: **{role}** — odaberite preporučeno pitanje ili napišite vlastiti upit:",
        "sources_label": "Izvori dokumentacije: ",
        "chat_placeholder": "Unesite pitanje o epilepsiji, prvoj pomoći ili podršci...",
        "len_warning": "Upit premašuje dozvoljenu dužinu ({max} znakova).",
        "limit_warning": "Dostignut je limit upita za ovu sesiju. Odaberite 'Novi razgovor'.",
        "search_spinner": "EpiPomoć pretražuje bazu i priprema odgovor...",
        "comm_error": "Greška pri komunikaciji sa servisom: {err}",
        "personas": {
            "patient": {
                "label": "Osoba s epilepsijom",
                "desc": "Praktični savjeti o svakodnevnim navikama, okidačima, terapiji i ličnom dnevniku napada.",
                "prompt": (
                    "Korisnik je osoba s epilepsijom. Prilagodi odgovor pacijentu: budi empatičan, "
                    "jasan i fokusiran na svakodnevne navike, okidače i sigurnost."
                ),
                "starters": [
                    "Koji su najčešći okidači napada i kako ih prevenirati u svakodnevici?",
                    "Kako nedostatak sna utiče na epileptične napade?",
                    "Koje su preporuke za siguran sport i obaveze na fakultetu?",
                    "Šta trebam zabilježiti i reći svom neurologu na kontroli?",
                ],
            },
            "witness": {
                "label": "Hitna pomoć / Svjedok",
                "desc": "Brzi, sažeti i smireni koraci prve pomoći u situaciji kada neko pored vas ima napad.",
                "prompt": (
                    "Korisnik je prolaznik ili svjedok napada. Odgovaraj maksimalno sažeto, smireno i "
                    "u jasnim numerisanim koracima za hitnu reakciju, bez suvišnog teksta."
                ),
                "starters": [
                    "Koji su ključni koraci prve pomoći tokom toničko-kloničkog napada?",
                    "Zašto se osobi tokom napada nikada ne smije stavljati predmet u usta?",
                    "Kada je obavezno odmah pozvati hitnu pomoć (124)?",
                    "Kako osobu pravilno okrenuti u bočni položaj nakon napada?",
                ],
            },
            "family": {
                "label": "Porodica / Edukatori",
                "desc": "Smjernice za roditelje, prijatelje, profesore i kolege o pružanju sigurne podrške.",
                "prompt": (
                    "Korisnik je član porodice, prijatelj ili profesor. Fokusiraj se na praktičnu "
                    "podršku uz očuvanje samostalnosti osobe s epilepsijom."
                ),
                "starters": [
                    "Kako pripremiti siguran prostor u školi, na fakultetu ili kod kuće?",
                    "Kako pomoći osobi nakon što epileptični napad prestane?",
                    "Kako objasniti epilepsiju vršnjacima i okolini bez stigme?",
                    "Koje informacije treba sadržavati plan za hitne slučajeve?",
                ],
            },
        },
        "diary_title": "Klinički dnevnik praćenja napada",
        "diary_subtitle": (
            "Evidentirajte trajanje, sate sna i potencijalne okidače. Podaci se automatski čuvaju "
            "i možete ih preuzeti kao strukturirani izvještaj za pregled kod neurologa."
        ),
        "diary_date": "Datum događaja",
        "diary_type": "Klasifikacija / opis napada",
        "diary_types": [
            "Toničko-klonički napad",
            "Apsans napad",
            "Fokalni napad",
            "Aura / prodromalni simptomi",
            "Neklasifikovano",
        ],
        "diary_duration": "Trajanje (minute)",
        "diary_sleep": "Trajanje sna prethodne noći (sati)",
        "diary_triggers": "Identifikovani okidači",
        "diary_trigger_options": [
            "Preskočena doza terapije",
            "Nedostatak sna",
            "Povišen stres / iscrpljenost",
            "Febrilno stanje / infekcija",
            "Hipoglikemija / dehidracija",
            "Konzumacija alkohola",
            "Fotostimulacija",
            "Bez poznatog okidača",
        ],
        "diary_notes": "Kliničke bilješke (postiktalni oporavak, okolnosti)",
        "diary_submit": "Sačuvaj evidenciju",
        "diary_not_specified": "Nije navedeno",
        "diary_warn_5min": "Evidentirano trajanje prelazi 5 minuta — obavezno obavijestite nadležnog neurologa.",
        "diary_saved": "Zapis je uspješno evidentiran i trajno sačuvan.",
        "diary_total": "Ukupno zapisa",
        "diary_avg_dur": "Prosječno trajanje",
        "diary_avg_sleep": "Prosjek sna",
        "diary_download": "Preuzmi izvještaj za neurologa",
        "diary_clear": "Obriši historiju",
        "diary_empty": "Trenutno nema zabilježenih unosa. Koristite obrazac iznad za kreiranje prvog zapisa.",
    },
    "EN": {
        "header_subtitle": "Educational AI assistant and clinical seizure diary for epilepsy support",
        "header_badge": "● Verified knowledge base (6 guides)",
        "api_missing": "Missing OPENAI_API_KEY. Please check the .env file in the root directory.",
        "index_spinner": "Preparing and loading verified knowledge base...",
        "emergency_title": "Emergency Protocol (112 / 911)",
        "emergency_desc": "Call emergency services immediately if:",
        "emergency_items": [
            "The seizure lasts longer than <b>5 minutes</b>",
            "The person does not wake up after the seizure",
            "A second seizure starts right after the first",
            "The seizure occurs in water or involves injury",
        ],
        "timer_title": "Seizure Duration Timer",
        "timer_start": "Start",
        "timer_stop": "Stop",
        "timer_alert": "⏱️ **{mins:02d}:{secs:02d}** — EXCEEDED 5 MINUTES! Call Emergency Services!",
        "timer_running": "⏱️ Duration: **{mins:02d}:{secs:02d}** (critical after 05:00)",
        "method_title": "Methodology & Limitations",
        "method_desc": (
            "Answers are generated strictly from verified educational documents using RAG architecture. "
            "This system does not diagnose conditions and does not replace a neurologist."
        ),
        "session_queries": "Queries in current session: **{count} / {max}**",
        "new_chat": "New Conversation",
        "home_screen": "Home Screen",
        "welcome_title": "Welcome to EpiPomoć",
        "welcome_desc": (
            "Select your profile so we can tailor the communication style, level of detail, and "
            "recommended tools to your current needs. You can switch profiles at any time during a chat."
        ),
        "selected_btn": "✓ Selected",
        "select_btn": "Select Profile",
        "continue_btn": "Continue as: {role}  →",
        "nav_chat": "AI Assistant",
        "nav_diary": "Seizure & Trigger Diary",
        "active_profile_hint": "Active profile: **{role}** — choose a suggested question or type your own:",
        "sources_label": "Documentation sources: ",
        "chat_placeholder": "Ask a question about epilepsy, first aid, or daily support...",
        "len_warning": "Query exceeds the maximum allowed length ({max} characters).",
        "limit_warning": "Session query limit reached. Please click 'New Conversation'.",
        "search_spinner": "EpiPomoć is searching the knowledge base and preparing an answer...",
        "comm_error": "Error communicating with the service: {err}",
        "personas": {
            "patient": {
                "label": "Person with Epilepsy",
                "desc": "Practical advice on daily habits, triggers, treatment adherence, and personal seizure tracking.",
                "prompt": (
                    "The user is a person living with epilepsy. Tailor the response to a patient: be empathetic, "
                    "clear, and focused on daily habits, triggers, and personal safety."
                ),
                "starters": [
                    "What are the most common seizure triggers and how can I prevent them?",
                    "How does lack of sleep affect epileptic seizures?",
                    "What are the recommendations for safe sports and university/work life?",
                    "What should I track and share with my neurologist at my checkup?",
                ],
            },
            "witness": {
                "label": "Emergency / Witness",
                "desc": "Fast, concise, and calm first-aid steps when someone next to you is having a seizure.",
                "prompt": (
                    "The user is a bystander or witness to a seizure. Respond as concisely and calmly as possible "
                    "using clear numbered emergency steps without unnecessary text."
                ),
                "starters": [
                    "What are the key first-aid steps during a tonic-clonic seizure?",
                    "Why must you NEVER put any object in someone's mouth during a seizure?",
                    "When is it mandatory to call emergency services immediately?",
                    "How do I safely place someone in the recovery position after a seizure?",
                ],
            },
            "family": {
                "label": "Family / Educators",
                "desc": "Guidelines for parents, friends, teachers, and colleagues on providing safe support.",
                "prompt": (
                    "The user is a family member, friend, or educator. Focus on practical support "
                    "while respecting the independence of the person with epilepsy."
                ),
                "starters": [
                    "How can we prepare a safe environment at school, university, or home?",
                    "How should I support someone right after an epileptic seizure ends?",
                    "How do we explain epilepsy to peers and others without stigma?",
                    "What information should an emergency seizure action plan include?",
                ],
            },
        },
        "diary_title": "Clinical Seizure Tracking Diary",
        "diary_subtitle": (
            "Log seizure duration, hours of sleep, and potential triggers. Entries are saved automatically "
            "and can be downloaded as a structured report for your neurologist appointment."
        ),
        "diary_date": "Date of Event",
        "diary_type": "Seizure Classification / Description",
        "diary_types": [
            "Tonic-clonic seizure",
            "Absence seizure",
            "Focal seizure",
            "Aura / prodromal symptoms",
            "Unclassified",
        ],
        "diary_duration": "Duration (minutes)",
        "diary_sleep": "Sleep duration the previous night (hours)",
        "diary_triggers": "Identified Triggers",
        "diary_trigger_options": [
            "Missed medication dose",
            "Lack of sleep",
            "High stress / exhaustion",
            "Fever / infection",
            "Hypoglycemia / dehydration",
            "Alcohol consumption",
            "Photic stimulation",
            "No known trigger",
        ],
        "diary_notes": "Clinical Notes (post-ictal recovery, circumstances)",
        "diary_submit": "Save Entry",
        "diary_not_specified": "Not specified",
        "diary_warn_5min": "Logged duration exceeds 5 minutes — be sure to inform your neurologist.",
        "diary_saved": "Entry has been successfully logged and permanently saved.",
        "diary_total": "Total Entries",
        "diary_avg_dur": "Average Duration",
        "diary_avg_sleep": "Average Sleep",
        "diary_download": "Download Report for Neurologist",
        "diary_clear": "Clear History",
        "diary_empty": "No entries logged yet. Use the form above to record your first entry.",
    },
}
