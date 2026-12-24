# -*- coding: utf-8 -*-
"""All copy for the xcode site (German primary, English second).
Text in [[double square brackets]] is rendered as a highlighted placeholder."""

BASE = "https://xcode.li"
EMAIL = "info@xcode.li"
PHONE = "+41772597140"        # tel: and WhatsApp links
PHONE_SHOW = "+41 77 259 71 40"
LASTMOD = "2026-12-17"

PATHS = {
    "de": {"home": "/", "it": "/it-support/", "web": "/webentwicklung/", "app": "/app-entwicklung/",
           "auto": "/automatisierung/", "imprint": "/impressum/", "privacy": "/datenschutz/",
           "services": "/leistungen/", "projects": "/projekte/"},
    "en": {"home": "/en/", "it": "/en/it-support/", "web": "/en/web-development/", "app": "/en/app-development/",
           "auto": "/en/automation/", "imprint": "/en/legal-notice/", "privacy": "/en/privacy/",
           "services": "/en/services/", "projects": "/en/projects/"},
}

UI = {
    "de": {
        "lang_attr": "de", "locale": "de_LI", "other": "en", "switch": "EN", "switch_title": "Switch to English",
        "skip": "Zum Inhalt springen", "menu": "Menü", "nav_label": "Hauptmenü", "theme": "Dunkles Design",
        "nav": [("services", "Leistungen"), ("projects", "Projekte"), ("process", "Arbeitsweise"), ("about", "Über mich"), ("faq", "FAQ")],
        "cta": "Erstgespräch", "cta_long": "Kostenloses Erstgespräch", "see_services": "Leistungen ansehen",
        "call": "Anrufen", "wa": "WhatsApp", "phone_lbl": "Telefon", "jump_label": "Springen zu",
        "jump": [("services", "Leistungen"), ("work", "Demos"), ("process", "Ablauf"), ("faq", "FAQ"), ("contact", "Kontakt")],
        "more": "Mehr erfahren", "home_crumb": "Start", "services_crumb": "Leistungen",
        "foot_tag": "IT, Websites und Software aus dem Rheintal. Persönlich, verständlich, zum Festpreis.",
        "foot_services": "Leistungen", "foot_company": "xcode", "foot_all": "Alle Leistungen", "foot_projects": "Projekte & Demos", "foot_contact": "Kontakt",
        "imprint": "Impressum", "privacy": "Datenschutz", "rights": "Alle Rechte vorbehalten.",
        "made": "Entwickelt in Liechtenstein",
        "other_services": "Weitere Leistungen", "includes": "Das ist enthalten", "usecases": "Typische Anlässe",
        "cta_band": "Lassen Sie uns über Ihr Projekt sprechen.",
        "nf_title": "Seite nicht gefunden", "nf_text": "Diese Seite gibt es nicht (mehr). Hier geht es zurück zur Startseite.",
        "nf_btn": "Zur Startseite",
    },
    "en": {
        "lang_attr": "en", "locale": "en_GB", "other": "de", "switch": "DE", "switch_title": "Auf Deutsch wechseln",
        "skip": "Skip to content", "menu": "Menu", "nav_label": "Main menu", "theme": "Dark mode",
        "nav": [("services", "Services"), ("projects", "Projects"), ("process", "How I work"), ("about", "About"), ("faq", "FAQ")],
        "cta": "Free intro call", "cta_long": "Book a free intro call", "see_services": "See services",
        "call": "Call", "wa": "WhatsApp", "phone_lbl": "Phone", "jump_label": "Jump to",
        "jump": [("services", "Services"), ("work", "Demos"), ("process", "Process"), ("faq", "FAQ"), ("contact", "Contact")],
        "more": "Learn more", "home_crumb": "Home", "services_crumb": "Services",
        "foot_tag": "IT, websites and software from the Rhine valley. Personal, clear, fixed price.",
        "foot_services": "Services", "foot_company": "xcode", "foot_all": "All services", "foot_projects": "Projects & demos", "foot_contact": "Contact",
        "imprint": "Legal notice", "privacy": "Privacy policy", "rights": "All rights reserved.",
        "made": "Built in Liechtenstein",
        "other_services": "More services", "includes": "What is included", "usecases": "Typical situations",
        "cta_band": "Let's talk about your project.",
        "nf_title": "Page not found", "nf_text": "This page does not exist (any more). Head back to the home page.",
        "nf_btn": "Back to home",
    },
}

SERVICES = {
    "it": {
        "icon": "support",
        "de": {
            "name": "IT-Support & Betreuung",
            "card": "Laufender Support für Ihre Büro-IT: Microsoft 365, Geräte, Backups und Sicherheit, zum planbaren Monatspreis.",
            "tags": "Helpdesk · Microsoft 365 · Backup",
            "title": "IT-Support Liechtenstein für KMU | xcode",
            "desc": "IT-Support für Unternehmen in Liechtenstein: Helpdesk, Microsoft 365, Geräte, Backups und Sicherheit zum planbaren Monatspreis. Jetzt Erstgespräch vereinbaren.",
            "h1": "IT-Support für Unternehmen in Liechtenstein",
            "lead": "Eine Ansprechperson für alles, was in Ihrem Büro mit Computern, Konten und Daten zu tun hat. Verständlich erklärt, schnell erreichbar und mit klar geregeltem Monatsbetrag.",
            "includes": [
                "Helpdesk per Telefon, E-Mail und Fernwartung",
                "Einrichtung und Verwaltung von Microsoft 365 oder Google Workspace",
                "Geräte-Setup für neue Mitarbeitende, damit am ersten Tag alles läuft",
                "Backups mit getesteter Wiederherstellung",
                "Updates, Virenschutz und ein sinnvoller Sicherheits-Grundschutz",
                "Dokumentation Ihrer IT-Landschaft, damit Sie nie abhängig sind",
            ],
            "usecases": [
                "Neues Büro oder neue Mitarbeitende: alles soll von Anfang an funktionieren",
                "Ihre bisherige IT-Betreuung fällt weg oder ist schwer erreichbar",
                "Sie möchten wissen, ob Ihre Daten wirklich gesichert sind",
                "Sie brauchen eine verlässliche Lösung ohne eigene IT-Abteilung",
            ],
            "svc_type": "IT-Support",
        },
        "en": {
            "name": "IT support & care",
            "card": "Ongoing support for your office IT: Microsoft 365, devices, backups and security, at a predictable monthly price.",
            "tags": "Helpdesk · Microsoft 365 · Backup",
            "title": "IT Support Liechtenstein for Small Business | xcode",
            "desc": "IT support for businesses in Liechtenstein: helpdesk, Microsoft 365, devices, backups and security at a predictable monthly price. Book a free intro call.",
            "h1": "IT support for businesses in Liechtenstein",
            "lead": "One point of contact for everything in your office that involves computers, accounts and data. Explained clearly, quick to reach and with a transparent monthly fee.",
            "includes": [
                "Helpdesk by phone, email and remote access",
                "Setup and administration of Microsoft 365 or Google Workspace",
                "Device setup for new staff so everything works on day one",
                "Backups with tested recovery",
                "Updates, antivirus and sensible baseline security",
                "Documentation of your IT setup so you are never locked in",
            ],
            "usecases": [
                "A new office or new employees: everything should work from the start",
                "Your current IT provider is leaving or hard to reach",
                "You want to know whether your data is really backed up",
                "You need something reliable without an in-house IT department",
            ],
            "svc_type": "IT support",
        },
    },
    "web": {
        "icon": "web",
        "de": {
            "name": "Webentwicklung",
            "card": "Mehrsprachige Websites, die schnell laden, bei Google gefunden werden und sich einfach pflegen lassen.",
            "tags": "Design · Deutsch/Englisch · SEO",
            "title": "Website erstellen lassen in Liechtenstein | xcode",
            "desc": "Webentwicklung in Liechtenstein: individuelle, schnelle Websites auf Deutsch und Englisch mit SEO von Anfang an. Festpreis nach kostenlosem Erstgespräch.",
            "h1": "Websites, die gefunden werden und Anfragen bringen",
            "lead": "Ich entwickle Auftritte ohne Baukasten-Look: schnell, mobil optimiert, auf Deutsch und Englisch, mit sauberer Suchmaschinen-Basis. Sie bekommen eine Website, die zu Ihrem Unternehmen passt und nicht nach Vorlage aussieht.",
            "includes": [
                "Individuelles Design nach Ihrer Marke, kein Standard-Theme",
                "Zweisprachig (Deutsch und Englisch), inklusive korrekter Sprachversionen für Google",
                "SEO von Anfang an: Seitenstruktur, Ladezeit, Meta-Daten, strukturierte Daten",
                "Kontaktformulare, Reservierung, Buchung oder Online-Shop auf Wunsch",
                "Datenschutzfreundlich: ohne unnötige Tracker und externe Schriften",
                "Hosting, Wartung und Updates als optionales Monatspaket",
            ],
            "usecases": [
                "Sie haben noch keine Website oder sie ist veraltet",
                "Sie möchten auch international gefunden werden",
                "Kundinnen und Kunden sollen online anfragen, reservieren oder buchen",
                "Ihre bestehende Seite ist langsam oder auf dem Handy unbrauchbar",
            ],
            "svc_type": "Webentwicklung",
        },
        "en": {
            "name": "Web development",
            "card": "Multilingual websites that load fast, get found on Google and are easy to maintain.",
            "tags": "Design · German/English · SEO",
            "title": "Website Development in Liechtenstein | xcode",
            "desc": "Web development in Liechtenstein: custom, fast websites in German and English with SEO built in. Fixed price after a free intro call.",
            "h1": "Websites that get found and bring enquiries",
            "lead": "I build sites without the template look: fast, mobile-first, in German and English, with a clean search-engine foundation. You get a website that fits your business instead of looking like a stock theme.",
            "includes": [
                "Custom design based on your brand, no stock theme",
                "Bilingual (German and English) with correct language versions for Google",
                "SEO from day one: structure, speed, metadata, structured data",
                "Contact forms, reservations, booking or an online shop if needed",
                "Privacy-friendly: no needless trackers or external fonts",
                "Hosting, maintenance and updates as an optional monthly plan",
            ],
            "usecases": [
                "You have no website yet, or it is outdated",
                "You want to be found internationally too",
                "Customers should be able to enquire, reserve or book online",
                "Your current site is slow or unusable on a phone",
            ],
            "svc_type": "Web development",
        },
    },
    "app": {
        "icon": "app",
        "de": {
            "name": "Apps & Software",
            "card": "Kundenportale, interne Tools und mobile Apps, dort wo Standardsoftware nicht passt.",
            "tags": "Web-Apps · Mobile · Schnittstellen",
            "title": "App- und Softwareentwicklung Liechtenstein | xcode",
            "desc": "Individuelle Software und Apps aus Liechtenstein: Kundenportale, interne Tools, mobile Apps und Schnittstellen. Ehrliche Beratung, Festpreis, klare Etappen.",
            "h1": "Software, die zu Ihren Abläufen passt",
            "lead": "Wenn Excel an seine Grenzen kommt oder keine Standardlösung zu Ihrem Betrieb passt, entwickle ich Software nach Mass: in kleinen Etappen, mit Vorschau und fixem Budget.",
            "includes": [
                "Web-Apps und Kundenportale mit Login und Dokumentenaustausch",
                "Interne Tools statt Excel-Chaos: Aufträge, Stunden, Rechnungen, Lager",
                "Mobile Apps für iOS und Android aus einer Code-Basis",
                "Schnittstellen zu Ihrer bestehenden Software (Buchhaltung, CRM, Kalender)",
                "Ehrliche Beratung: reicht eine Web-App, oder braucht es wirklich eine native App?",
                "Lieferung in Etappen, damit Sie früh sehen, was entsteht",
            ],
            "usecases": [
                "Sie verwalten Kunden oder Aufträge noch in Tabellen und E-Mails",
                "Ihre Kundschaft soll Dokumente und Status selbst einsehen können",
                "Sie haben eine App-Idee und möchten wissen, was sie realistisch kostet",
                "Ihre Programme sollen endlich miteinander sprechen",
            ],
            "svc_type": "Software- und App-Entwicklung",
        },
        "en": {
            "name": "Apps & software",
            "card": "Client portals, internal tools and mobile apps, where off-the-shelf software does not fit.",
            "tags": "Web apps · Mobile · Integrations",
            "title": "App & Software Development Liechtenstein | xcode",
            "desc": "Custom software and apps from Liechtenstein: client portals, internal tools, mobile apps and integrations. Honest advice, fixed price, clear milestones.",
            "h1": "Software that fits the way you work",
            "lead": "When spreadsheets hit their limits or no standard product fits your business, I build custom software: in small milestones, with previews and a fixed budget.",
            "includes": [
                "Web apps and client portals with login and document exchange",
                "Internal tools instead of spreadsheet chaos: jobs, hours, invoices, stock",
                "Mobile apps for iOS and Android from one codebase",
                "Integrations with your existing software (accounting, CRM, calendar)",
                "Honest advice: is a web app enough, or do you really need a native app?",
                "Delivery in milestones so you see progress early",
            ],
            "usecases": [
                "You still manage customers or jobs in spreadsheets and email",
                "Your customers should see documents and status themselves",
                "You have an app idea and want to know what it realistically costs",
                "Your tools should finally talk to each other",
            ],
            "svc_type": "Software and app development",
        },
    },
    "auto": {
        "icon": "auto",
        "de": {
            "name": "Automatisierung",
            "card": "Wiederkehrende Abläufe zwischen Ihren Programmen automatisieren: Anfragen, Rechnungen, Berichte.",
            "tags": "Workflows · Integration · KI-Helfer",
            "title": "Prozessautomatisierung Liechtenstein | xcode",
            "desc": "Automatisierung für Unternehmen in Liechtenstein: Anfragen, Rechnungen und Berichte laufen von selbst. Digital-Check, Workflows, KI-Helfer mit Freigabe.",
            "h1": "Weniger Handarbeit, mehr Zeit fürs Geschäft",
            "lead": "Viele Büroabläufe bestehen aus Kopieren, Einfügen und Nachfragen. Ich verbinde Ihre Programme so, dass Routinearbeit von selbst läuft und Sie nur noch entscheiden.",
            "includes": [
                "Anfragen, Rechnungen und Berichte automatisch weiterverarbeiten",
                "Verbindung von CRM, Buchhaltung, Kalender und E-Mail",
                "Erinnerungen, Benachrichtigungen und Dokumentenabläufe",
                "Digital-Check: Wo verlieren Sie heute am meisten Zeit?",
                "KI-gestützte Helfer, wo sinnvoll, immer mit menschlicher Freigabe",
                "Überwachung, damit Automationen zuverlässig weiterlaufen",
            ],
            "usecases": [
                "Anfragen von der Website sollen direkt im richtigen System landen",
                "Rechnungen und Offerten werden noch von Hand erstellt",
                "Mitarbeitende übertragen Daten zwischen Programmen",
                "Sie möchten KI nutzen, aber kontrolliert und datenschutzkonform",
            ],
            "svc_type": "Prozessautomatisierung",
        },
        "en": {
            "name": "Automation",
            "card": "Automate recurring tasks between your tools: enquiries, invoices, reports.",
            "tags": "Workflows · Integration · AI helpers",
            "title": "Business Process Automation Liechtenstein | xcode",
            "desc": "Automation for businesses in Liechtenstein: enquiries, invoices and reports run by themselves. Digital check, workflows and AI helpers with human approval.",
            "h1": "Less manual work, more time for your business",
            "lead": "Many office routines are copy, paste and chasing answers. I connect your tools so routine work runs on its own and you only make the decisions.",
            "includes": [
                "Automatically process enquiries, invoices and reports",
                "Connect CRM, accounting, calendar and email",
                "Reminders, notifications and document workflows",
                "Digital check: where do you lose the most time today?",
                "AI helpers where they make sense, always with human approval",
                "Monitoring so automations keep running reliably",
            ],
            "usecases": [
                "Website enquiries should land in the right system straight away",
                "Invoices and quotes are still created by hand",
                "Staff copy data between programs",
                "You want to use AI, but in a controlled, privacy-conscious way",
            ],
            "svc_type": "Business process automation",
        },
    },
}
SERVICE_ORDER = ["it", "web", "app", "auto"]

HOME = {
    "de": {
        "title": "xcode | IT-Support, Websites & Software in Liechtenstein",
        "desc": "IT aus Liechtenstein: IT-Support, Webentwicklung, Apps und Automatisierung für Unternehmen in Liechtenstein, der Schweiz und ganz Europa. Festpreis, DE/EN.",
        "eyebrow": "Freelance IT · Liechtenstein",
        "h1": "IT, Websites und Software <em>aus Liechtenstein.</em>",
        "lead": "xcode ist Ihr persönlicher IT-Partner in Liechtenstein: von der Büro-IT über die neue Website bis zur Software nach Mass. Ein Ansprechpartner, klare Preise, Website und Dokumentation in Deutsch und Englisch.",
        "chips": ["Festpreis statt Stundenzähler", "Ein Ansprechpartner", "Datenschutz von Anfang an"],
        "sv_eyebrow": "Leistungen", "sv_h2": "Vier Leistungen. Ein Ansprechpartner.", "sv_split": "Alles aus einer Hand.",
        "sv_lead": "Sie müssen nicht vier Dienstleister koordinieren. Ich übernehme IT-Betreuung, Website, Software und Automatisierung aus einer Hand.",
        "show_eyebrow": "In der Praxis", "show_h2": "So sieht das im Alltag aus.",
        "show_lead": "Vier typische Beispiele dafür, was Sie am Ende in der Hand haben.",
        "show_note": "Illustrierte Beispiele, keine Kundenprojekte.", "show_tag": "Beispiel",
        "show": {
            "it": {"t": "Erster Arbeitstag ohne Chaos",
                   "p": "Laptop, Konten und Zugriffe sind eingerichtet, bevor die neue Mitarbeiterin ins Büro kommt. Backups laufen nachts und werden regelmässig testweise wiederhergestellt.",
                   "m": {"ticket": "Ticket #1042", "badge": "Erledigt", "title": "Onboarding · Anna M.",
                         "rows": [("Laptop eingerichtet", "08:05"), ("Microsoft-365-Konto", "08:12"), ("Drucker & WLAN", "08:20"), ("Backup aktiv", "08:24")],
                         "backup": "Letztes Backup heute 02:00 · Wiederherstellung getestet"}},
            "web": {"t": "Eine Website, die gefunden wird",
                    "p": "Zweisprachig, schnell auf dem Handy und so aufgebaut, dass Google versteht, was Sie anbieten und wo.",
                    "m": {"url": "ihre-firma.li", "snip_title": "Schreinerei Muster | Massmöbel aus Eschen",
                          "snip_desc": "Küchen, Einbauschränke und Innenausbau nach Mass. Beratung vor Ort im Rheintal.",
                          "chips": ["Mobil optimiert", "DE · EN", "Schnell geladen"]}},
            "app": {"t": "Ein Portal für Ihre Kundschaft",
                    "p": "Kundinnen und Kunden sehen den Stand ihres Auftrags und laden Dokumente selbst herunter, statt anzurufen und nachzufragen.",
                    "m": {"head": "Kundenportal", "job": "Auftrag #318", "jobdesc": "Einbauschrank Wohnzimmer",
                          "steps": ["Bestätigt", "In Arbeit", "Fertig"], "docs_h": "Dokumente",
                          "docs": ["Offerte.pdf", "Lieferschein.pdf"], "toast": "Neues Dokument verfügbar"}},
            "auto": {"t": "Anfrage rein, Offerte raus",
                     "p": "Eine Anfrage über die Website landet automatisch im CRM, die Offerte wird vorbereitet, und Sie geben sie nur noch frei.",
                     "m": {"nodes": [("Anfrage über die Website", "09:14"), ("Kontakt im CRM angelegt", "09:14"),
                                     ("Offerte als Entwurf erstellt", "09:15"), ("Wartet auf Ihre Freigabe", "")],
                           "btn": "Freigeben"}},
        },
        "why_eyebrow": "Warum xcode", "why_h2": "Technik, die Sie verstehen.",
        "why": [
            ("Persönlich statt anonym", "Sie sprechen direkt mit der Person, die Ihr Projekt umsetzt, ohne Ticket-Warteschleife."),
            ("Klare Preise", "Projekte zum Festpreis nach einem kostenlosen Erstgespräch, Betreuung zum planbaren Monatsbetrag."),
            ("Sauber gebaut", "Moderne, schnelle Technik, dokumentiert und so aufgesetzt, dass Sie nicht von mir abhängig bleiben."),
            ("Datenschutz inklusive", "Sparsame Datenerhebung, DSGVO-taugliche Setups und Hosting-Empfehlungen für die Schweiz und die EU."),
        ],
        "pr_eyebrow": "Arbeitsweise", "pr_h2": "Vom ersten Gespräch bis zum laufenden Betrieb.",
        "pr_lead": "Vier Schritte, damit Sie jederzeit wissen, wo Ihr Projekt steht und was es kostet.",
        "res": "Sie bekommen",
        "steps": [
            ("Kennenlernen", "Ein kurzes Gespräch: Sie erzählen, was Sie vorhaben, ich sage ehrlich, was sinnvoll ist.", "Eine ehrliche Einschätzung"),
            ("Konzept", "Wir klären Ziele, Abläufe, Daten und Datenschutz, bevor gebaut wird.", "Angebot zum Festpreis"),
            ("Umsetzung", "Ich baue in Etappen. Sie sehen laufend eine Vorschau und geben frei.", "Ein fertiges, getestetes System"),
            ("Betrieb", "Auf Wunsch betreue ich alles weiter: Updates, Sicherheit, Änderungen.", "Planbare Monatskosten"),
        ],
        "ab_eyebrow": "Über mich", "ab_h2": "Hallo, ich bin Haider.",
        "ab_p": [
            "Ich bin Informatiker mit einem Bachelor in Computer Science und studiere aktuell Information Systems an der Universität Liechtenstein. Im Berufsalltag arbeite ich in der Kundenbetreuung und weiss, wie wichtig verständliche Antworten und verlässliche Technik sind.",
            "Mit xcode baue ich genau das für Unternehmen in der Region auf: IT, die einfach funktioniert, und digitale Lösungen, die zum Betrieb passen.",
        ],
        "facts": [("Standort", "Liechtenstein"), ("Region", "FL · Schweiz · Österreich · Europa"), ("Sprachen", "Englisch, Deutsch, Urdu, Punjabi"), ("Fokus", "IT-Support, Web, Software")],
        "faq_eyebrow": "FAQ", "faq_h2": "Häufige Fragen",
        "faq": [
            ("Was kostet eine Website oder IT-Betreuung?", "Das hängt vom Umfang ab. Nach einem kostenlosen Erstgespräch erhalten Sie ein Angebot zum Festpreis. IT-Support gibt es als planbaren Monatsbetrag oder nach Aufwand."),
            ("Arbeiten Sie nur in Liechtenstein?", "Nein. Vor Ort betreue ich Unternehmen in Liechtenstein, der Ostschweiz und Vorarlberg. Websites, Apps und Automatisierung setze ich remote für Kundinnen und Kunden in ganz Europa um, auf Deutsch oder Englisch."),
            ("Wie lange dauert ein Projekt?", "Eine typische Unternehmenswebsite ist in wenigen Wochen online. Grössere Software-Projekte liefere ich in Etappen. Den Zeitplan erhalten Sie mit dem Angebot."),
            ("Wem gehören Website und Code am Ende?", "Ihnen. Inhalte, Zugänge und der für Sie erstellte Code gehören Ihnen. Die Details halten wir im Vertrag fest."),
            ("Ist eine zweisprachige Website möglich?", "Ja. Websites auf Deutsch und Englisch sind der Normalfall, inklusive sauberer Suchmaschinen-Einstellungen für beide Sprachen."),
        ],
        "ct_eyebrow": "Kontakt", "ct_h2": "Erzählen Sie mir, was Sie vorhaben.",
        "ct_lead": "Kostenloses Erstgespräch, unverbindlich, vor Ort im Rheintal oder per Video. Ich melde mich in der Regel am nächsten Werktag.",
        "ct_rows": [("E-Mail", "mail"), ("Telefon", "phone"), ("Standort", "Liechtenstein"), ("Sprachen", "Deutsch · English")],
        "f_name": "Name", "f_company": "Unternehmen (optional)", "f_email": "E-Mail", "f_topic": "Worum geht es?",
        "f_topics": ["IT-Support", "Website", "App / Software", "Automatisierung", "Etwas anderes"],
        "f_msg": "Ihre Nachricht", "f_send": "Nachricht vorbereiten",
        "f_note": "Beim Absenden öffnet sich Ihr E-Mail-Programm mit der vorbereiteten Nachricht. Es werden keine Daten auf dieser Website gespeichert.",
        "biz_desc": "xcode ist ein Freelance-IT-Unternehmen in Liechtenstein: IT-Support, Webentwicklung, App- und Softwareentwicklung sowie Automatisierung für Unternehmen in Liechtenstein, der Schweiz, Österreich, Deutschland und europaweit.",
    },
    "en": {
        "title": "xcode | IT Support, Websites & Software in Liechtenstein",
        "desc": "IT from Liechtenstein: IT support, web development, apps and automation for businesses in Liechtenstein, Switzerland and across Europe. Fixed price.",
        "eyebrow": "Freelance IT · Liechtenstein",
        "h1": "IT, websites and software <em>from Liechtenstein.</em>",
        "lead": "xcode is your personal IT partner in Liechtenstein: from office IT and a new website to custom software. One point of contact, clear prices, website and documentation in German and English.",
        "chips": ["Fixed price, no ticking clock", "One point of contact", "Privacy by design"],
        "sv_eyebrow": "Services", "sv_h2": "Four services. One point of contact.", "sv_split": "All from one place.",
        "sv_lead": "You do not have to coordinate four providers. I take care of IT support, your website, software and automation in one place.",
        "show_eyebrow": "In practice", "show_h2": "What this looks like day to day.",
        "show_lead": "Four typical examples of what you end up with.",
        "show_note": "Illustrated examples, not client projects.", "show_tag": "Example",
        "show": {
            "it": {"t": "A first day without chaos",
                   "p": "Laptop, accounts and access are ready before your new colleague walks in. Backups run every night and are test-restored regularly.",
                   "m": {"ticket": "Ticket #1042", "badge": "Done", "title": "Onboarding · Anna M.",
                         "rows": [("Laptop set up", "08:05"), ("Microsoft 365 account", "08:12"), ("Printer & Wi-Fi", "08:20"), ("Backup active", "08:24")],
                         "backup": "Last backup today 02:00 · restore tested"}},
            "web": {"t": "A website that gets found",
                    "p": "Bilingual, fast on a phone and structured so Google understands what you offer and where.",
                    "m": {"url": "your-company.li", "snip_title": "Muster Joinery | Custom furniture from Eschen",
                          "snip_desc": "Kitchens, built-in wardrobes and interiors made to measure. On-site advice in the Rhine valley.",
                          "chips": ["Mobile-first", "DE · EN", "Loads fast"]}},
            "app": {"t": "A portal for your customers",
                    "p": "Customers see where their job stands and download documents themselves instead of calling to ask.",
                    "m": {"head": "Client portal", "job": "Job #318", "jobdesc": "Living-room wardrobe",
                          "steps": ["Confirmed", "In progress", "Done"], "docs_h": "Documents",
                          "docs": ["Quote.pdf", "Delivery-note.pdf"], "toast": "New document available"}},
            "auto": {"t": "Enquiry in, quote out",
                     "p": "An enquiry from your website lands in your CRM automatically, a quote is drafted, and all you do is approve it.",
                     "m": {"nodes": [("Enquiry via your website", "09:14"), ("Contact created in CRM", "09:14"),
                                     ("Quote drafted", "09:15"), ("Waiting for your approval", "")],
                           "btn": "Approve"}},
        },
        "why_eyebrow": "Why xcode", "why_h2": "Technology you can understand.",
        "why": [
            ("Personal, not anonymous", "You talk directly to the person doing your project, with no ticket queue in between."),
            ("Clear prices", "Projects at a fixed price after a free intro call, ongoing care at a predictable monthly fee."),
            ("Built properly", "Modern, fast technology, documented and set up so you do not stay dependent on me."),
            ("Privacy included", "Minimal data collection, GDPR-ready setups and hosting recommendations for Switzerland and the EU."),
        ],
        "pr_eyebrow": "How I work", "pr_h2": "From the first chat to everyday operation.",
        "pr_lead": "Four steps so you always know where your project stands and what it costs.",
        "res": "You get",
        "steps": [
            ("Get to know", "A short conversation: you tell me what you have in mind, I tell you honestly what makes sense.", "An honest assessment"),
            ("Concept", "We clarify goals, workflows, data and privacy before anything gets built.", "A fixed-price quote"),
            ("Build", "I build in milestones. You see a live preview and approve each stage.", "A finished, tested system"),
            ("Operate", "If you like, I keep looking after everything: updates, security, changes.", "Predictable monthly costs"),
        ],
        "ab_eyebrow": "About", "ab_h2": "Hi, I'm Haider.",
        "ab_p": [
            "I'm a computer scientist with a Bachelor's degree in Computer Science, currently studying Information Systems at the University of Liechtenstein. In my day job I work in customer support, so I know how much clear answers and reliable technology matter.",
            "With xcode I build exactly that for businesses in the region: IT that simply works, and digital solutions that fit the way you operate.",
        ],
        "facts": [("Based in", "Liechtenstein"), ("Region", "FL · Switzerland · Austria · Europe"), ("Languages", "English, German, Urdu, Punjabi"), ("Focus", "IT support, web, software")],
        "faq_eyebrow": "FAQ", "faq_h2": "Frequently asked questions",
        "faq": [
            ("What does a website or IT support cost?", "It depends on the scope. After a free intro call you receive a fixed-price quote. IT support is available as a predictable monthly fee or by time spent."),
            ("Do you only work in Liechtenstein?", "No. On-site support covers Liechtenstein, Eastern Switzerland and Vorarlberg. Websites, apps and automation I deliver remotely for clients across Europe, in English or German."),
            ("How long does a project take?", "A typical company website is online within a few weeks. Larger software projects are delivered in milestones. You get the schedule with the quote."),
            ("Who owns the website and code in the end?", "You do. Content, access and the code created for you belong to you. We put the details in the contract."),
            ("Can the website be bilingual?", "Yes. Websites in German and English are the norm, including correct search-engine settings for both languages."),
        ],
        "ct_eyebrow": "Contact", "ct_h2": "Tell me what you have in mind.",
        "ct_lead": "Free intro call, no obligation, on site in the Rhine valley or by video. I usually reply on the next working day.",
        "ct_rows": [("Email", "mail"), ("Phone", "phone"), ("Location", "Liechtenstein"), ("Languages", "English · Deutsch")],
        "f_name": "Name", "f_company": "Company (optional)", "f_email": "Email", "f_topic": "What is it about?",
        "f_topics": ["IT support", "Website", "App / software", "Automation", "Something else"],
        "f_msg": "Your message", "f_send": "Prepare message",
        "f_note": "On sending, your email program opens with the prepared message. No data is stored on this website.",
        "biz_desc": "xcode is a freelance IT business in Liechtenstein, offering IT support, web development, app and software development and automation for businesses in Liechtenstein, Switzerland, Austria, Germany and across Europe.",
    },
}

LEGAL = {
    "de": {
        "imprint": {
            "title": "Impressum | xcode", "desc": "Impressum und Anbieterkennzeichnung von xcode, Liechtenstein.", "h1": "Impressum",
            "html": """
<h2>Anbieter</h2>
<p>xcode<br>Inhaber: Haider Anjum<br>Haldengasse 41<br>9492 Eschen<br>Fürstentum Liechtenstein</p>
<h2>Kontakt</h2>
<p>E-Mail: <a href="mailto:{email}">{email}</a><br>Telefon: +41 77 259 71 40</p>
<h2>Unternehmensangaben</h2>
<p>Rechtsform: Einzelunternehmen</p>
<h2>Haftung für Inhalte</h2>
<p>Die Inhalte dieser Website wurden mit grösster Sorgfalt erstellt. Für die Richtigkeit, Vollständigkeit und Aktualität der Inhalte kann jedoch keine Gewähr übernommen werden.</p>
<h2>Haftung für Links</h2>
<p>Diese Website kann Links zu externen Websites Dritter enthalten, auf deren Inhalte kein Einfluss besteht. Für diese Inhalte ist stets der jeweilige Anbieter verantwortlich.</p>
<h2>Urheberrecht</h2>
<p>Texte, Grafiken und Gestaltung dieser Website unterliegen dem Urheberrecht. Eine Verwendung ausserhalb der gesetzlichen Schranken bedarf der vorherigen Zustimmung.</p>
""",
        },
        "privacy": {
            "title": "Datenschutzerklärung | xcode", "desc": "Datenschutzerklärung von xcode: welche Daten bei Besuch und Kontaktaufnahme verarbeitet werden und welche Rechte Sie haben.", "h1": "Datenschutzerklärung",
            "html": """
<h2>1. Verantwortlicher</h2>
<p>xcode, Haider Anjum, 9492 Liechtenstein. E-Mail: <a href="mailto:{email}">{email}</a></p>
<h2>2. Besuch dieser Website</h2>
<p>Diese Website verwendet keine Cookies, keine Analyse- oder Tracking-Dienste und keine extern geladenen Schriften oder Skripte. Beim Aufruf verarbeitet der Hosting-Anbieter technisch notwendige Daten (z. B. IP-Adresse, Datum und Uhrzeit, aufgerufene Seite) in Server-Logfiles, um die Seite auszuliefern und den Betrieb zu sichern.</p>
<p>Wenn Sie das helle oder dunkle Design selbst wählen, wird diese Einstellung nur lokal in Ihrem Browser gespeichert (Local Storage) und nicht an mich oder Dritte übertragen. Sie können sie jederzeit über die Browser-Einstellungen löschen.</p>
<h2>3. Kontaktaufnahme</h2>
<p>Wenn Sie per E-Mail oder über das Kontaktformular Kontakt aufnehmen, öffnet sich Ihr E-Mail-Programm. Ihre Angaben (z. B. Name, E-Mail-Adresse, Nachricht) werden nur zur Bearbeitung Ihrer Anfrage verwendet und nicht an Dritte weitergegeben. Rechtsgrundlage ist Ihre Anfrage bzw. die Anbahnung eines Vertrags.</p>
<h2>4. Speicherdauer</h2>
<p>Anfragen werden gelöscht, sobald sie erledigt sind und keine gesetzlichen Aufbewahrungspflichten bestehen.</p>
<h2>5. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Wenden Sie sich dazu an die oben genannte Adresse. Zudem können Sie sich bei der zuständigen Aufsichtsbehörde beschweren, in Liechtenstein bei der Datenschutzstelle des Fürstentums Liechtenstein.</p>
""",
        },
    },
    "en": {
        "imprint": {
            "title": "Legal Notice | xcode", "desc": "Legal notice and provider details of xcode, Liechtenstein.", "h1": "Legal notice",
            "html": """
<h2>Provider</h2>
<p>xcode<br>Owner: Haider Anjum<br>Haldengasse 41<br>9492 Eschen<br>Principality of Liechtenstein</p>
<h2>Contact</h2>
<p>Email: <a href="mailto:{email}">{email}</a><br>Phone: +41 77 259 71 40</p>
<h2>Business details</h2>
<p>Legal form: Sole proprietorship</p>
<h2>Liability for content</h2>
<p>The content of this website has been prepared with great care. However, no guarantee can be given for its accuracy, completeness or timeliness.</p>
<h2>Liability for links</h2>
<p>This website may contain links to third-party websites over whose content I have no influence. The respective provider is always responsible for that content.</p>
<h2>Copyright</h2>
<p>Texts, graphics and design of this website are protected by copyright. Any use beyond the limits of the law requires prior consent.</p>
""",
        },
        "privacy": {
            "title": "Privacy Policy | xcode", "desc": "Privacy policy of xcode: which data is processed when you visit or contact us, and which rights you have.", "h1": "Privacy policy",
            "html": """
<h2>1. Controller</h2>
<p>xcode, Haider Anjum, 9492 Liechtenstein. Email: <a href="mailto:{email}">{email}</a></p>
<h2>2. Visiting this website</h2>
<p>This website uses no cookies, no analytics or tracking services and no externally loaded fonts or scripts. When you visit, the hosting provider processes technically necessary data (e.g. IP address, date and time, requested page) in server log files to deliver the page and keep it secure.</p>
<p>If you choose the light or dark design yourself, that setting is stored only locally in your browser (local storage) and is never sent to me or anyone else. You can delete it at any time in your browser settings.</p>
<h2>3. Contacting me</h2>
<p>When you contact me by email or via the contact form, your email program opens. Your details (e.g. name, email address, message) are used only to handle your enquiry and are not passed on to third parties. The legal basis is your enquiry or the preparation of a contract.</p>
<h2>4. Retention</h2>
<p>Enquiries are deleted once they are resolved and no statutory retention duties apply.</p>
<h2>5. Your rights</h2>
<p>You have the right of access, rectification, erasure, restriction of processing, data portability and objection. Please contact the address above. You may also lodge a complaint with the competent supervisory authority; in Liechtenstein this is the Data Protection Authority (Datenschutzstelle) of the Principality of Liechtenstein.</p>
""",
        },
    },
}

# Photos (Unsplash licence, free for commercial use; sources and photographers in brand/photo-credits.md).
# file stem in src/assets/photos, widths available, size of the largest file, alt text per language
PHOTOS = {
    "hero": {"file": "hero", "widths": (900, 1400, 1920), "size": (1920, 1280),
             "de": "Vaduz im Herbst, dahinter das Rheintal und die verschneiten Schweizer Alpen",
             "en": "Vaduz in autumn, with the Rhine valley and the snow-covered Swiss Alps behind"},
    "band": {"file": "liechtenstein", "widths": (900, 1400, 1920), "size": (1920, 1280),
             "de": "Schloss Vaduz vor den verschneiten Alpen im Herbst",
             "en": "Vaduz Castle in front of the snow-covered Alps in autumn"},
    "it": {"file": "it-support", "widths": (700, 1400, 2000), "size": (2000, 1339),
           "de": "Netzwerk-Switch mit Glasfaserkabeln in einem Serverschrank",
           "en": "Network switch with fibre-optic cables in a server rack"},
    "web": {"file": "web", "widths": (700, 1400, 2000), "size": (2000, 1333),
            "de": "Arbeitsplatz mit zwei Bildschirmen, auf denen Webdesigns zu sehen sind",
            "en": "Desk with two screens showing website designs"},
    "app": {"file": "app", "widths": (700, 1400, 2000), "size": (2000, 1333),
            "de": "Hand hält ein Smartphone mit einer Dashboard-App",
            "en": "Hand holding a smartphone showing a dashboard app"},
    "auto": {"file": "automation", "widths": (700, 1400, 2000), "size": (2000, 1360),
             "de": "Papierkram, Taschenrechner und Laptop: Arbeit, die sich automatisieren lässt",
             "en": "Paperwork, a calculator and a laptop: work that can be automated"},
}

# Full-width Vaduz band on the homepage
BAND = {
    "de": {"eyebrow": "Liechtenstein", "h2": "Aus Liechtenstein.<br>Für das Rheintal und darüber hinaus.",
           "p": "Kurze Wege, persönliche Betreuung und Termine vor Ort, wenn es nötig ist."},
    "en": {"eyebrow": "Liechtenstein", "h2": "Based in Liechtenstein.<br>Working across the Rhine valley and beyond.",
           "p": "Short distances, personal support and on-site visits when you need them."},
}

# Small glass note in the corner of the homepage hero (same promise as the contact section)
HERO_NOTE = {
    "de": "Antwort meist am nächsten Werktag",
    "en": "Usually a reply the next working day",
}

# Stats row under "About" (numbers count up when they scroll into view)
STATS = {
    "de": [("4", "Leistungen aus einer Hand"), ("1", "fester Ansprechpartner"), ("3", "Länder: FL, CH, AT"), ("2", "Sprachen: Deutsch, Englisch")],
    "en": [("4", "services from one place"), ("1", "single point of contact"), ("3", "countries: FL, CH, AT"), ("2", "languages: German, English")],
}

# Concept demos (fictional brands) shown in the "Konzepte" row on the homepage
WORK_HEAD = {
    "de": {"eyebrow": "Konzepte", "h2": "Websites, die mehr können.",
           "lead": "Konzept-Demos für erfundene Marken: Scroll-Story, Online-Buchung, Bestellen mit Küchen-Ansicht und mehr. Öffnen und ausprobieren.",
           "note": "Erfundene Marken, keine Kundenprojekte.", "open": "Demo öffnen"},
    "en": {"eyebrow": "Concepts", "h2": "Websites that do more.",
           "lead": "Concept demos for made-up brands: a scroll story, online booking, ordering with a kitchen view and more. Open one and try it out.",
           "note": "Fictional brands, not client projects.", "open": "Open demo"},
}
WORK = [
    {"href": "/work/emberbun/", "name": "Ember & Bun", "id": "emberbun", "home": True,
     "poster": "/assets/work/emberbun/start.webp", "video": "/assets/work/emberbun/clips/a.mp4",
     "de": {"alt": "Burger-Website Ember & Bun: Der Burger schwebt in seine Schichten zerlegt vor schwarzem Hintergrund",
            "tag": "Konzept · Gastronomie", "t": "Scroll-Story mit Video",
            "p": "Die Zutaten fallen aufs Brötchen, der Burger öffnet sich beim Scrollen in seine Schichten und landet am Ende in der Auswahl.",
            "built": ["Intro aus drei Videoclips, Bild für Bild an die Scroll-Position gekoppelt",
                      "Explosionsansicht des Burgers mit beschrifteten Schichten",
                      "Landung in der Produktauswahl zum Schluss, rückwärts beim Hochscrollen",
                      "Läuft auf Handy und Desktop, alles selbst gehostet"],
            "chips": ["Scroll-Animation", "Video", "Mobil"]},
     "en": {"alt": "Ember & Bun burger website: the burger floats apart into its layers on a black background",
            "tag": "Concept · Restaurant", "t": "Video scroll story",
            "p": "The ingredients drop onto the bun, the burger opens into its layers as you scroll and finally lands in the line-up.",
            "built": ["Intro from three video clips, tied frame by frame to the scroll position",
                      "Exploded view of the burger with labelled layers",
                      "Lands in the product line-up at the end, and plays backwards when you scroll up",
                      "Works on phone and desktop, everything self-hosted"],
            "chips": ["Scroll animation", "Video", "Mobile"]}},
    {"href": "/work/lumo/", "name": "Salon Lumo", "id": "lumo", "home": True,
     "poster": "/assets/work/lumo/poster.webp", "video": None,
     "de": {"alt": "Website des Coiffeursalons Lumo mit Online-Terminbuchung und nächstem freien Termin",
            "tag": "Konzept · Coiffeur", "t": "Online-Terminbuchung",
            "p": "Leistung, Person und Zeit wählen: Freie Termine kommen live aus dem Teamkalender, und das Team sieht die Buchung sofort im Tagesplan.",
            "built": ["Buchung in vier Schritten: Leistung, Person, Termin, Angaben",
                      "Freie Zeiten aus dem Teamkalender berechnet, passend zur Dauer",
                      "Team-Ansicht mit Tagesplan, Auslastung und geplantem Umsatz",
                      "Kalendereintrag zum Herunterladen, Deutsch und Englisch"],
            "chips": ["Online-Buchung", "Team-Kalender", "DE · EN"]},
     "en": {"alt": "Salon Lumo hair salon website with online booking and the next free appointment",
            "tag": "Concept · Hair salon", "t": "Online booking",
            "p": "Pick a service, a stylist and a time: free slots come live from the team calendar, and the team sees the booking in its day plan straight away.",
            "built": ["Booking in four steps: service, stylist, time, details",
                      "Free times calculated from the team calendar, matched to the length of the service",
                      "Team view with day plan, utilisation and planned revenue",
                      "Calendar file to download, German and English"],
            "chips": ["Online booking", "Team calendar", "DE · EN"]}},
    {"href": "/work/fuoco/", "name": "Pizzeria Fuoco", "id": "fuoco", "home": True,
     "poster": "/assets/work/fuoco/poster.webp", "video": None,
     "de": {"alt": "Website der Pizzeria Fuoco mit Online-Bestellung, Tischreservation und einer Pizza Margherita",
            "tag": "Konzept · Restaurant", "t": "Online bestellen & reservieren",
            "p": "Pizza zusammenstellen, Abholzeit oder Lieferung wählen, bestellen. Die Küche sieht die Bestellung sofort auf dem Tablet, ohne Provision an eine Plattform.",
            "built": ["Speisekarte mit Grössen und Extras, Warenkorb mit Live-Preis",
                      "Abholen oder liefern: Lieferzonen nach Postleitzahl, Mindestbestellwert, Gebühren",
                      "Freie Zeitfenster nach Ofen-Kapazität, Vorbestellen wenn geschlossen",
                      "Küchen-Ansicht mit Bestell-Status, Tischreservation und «Viel los»-Schalter"],
            "chips": ["Online-Bestellung", "Reservation", "Küchen-Ansicht"]},
     "en": {"alt": "Pizzeria Fuoco website with online ordering, table booking and a pizza margherita",
            "tag": "Concept · Restaurant", "t": "Online ordering & table booking",
            "p": "Build a pizza, choose pick-up or delivery, order. The kitchen sees the order on its tablet straight away, with no commission to a platform.",
            "built": ["Menu with sizes and extras, cart with live prices",
                      "Pick-up or delivery: zones by postcode, minimum order, fees",
                      "Free time slots based on oven capacity, pre-ordering when closed",
                      "Kitchen view with order status, table bookings and a busy switch"],
            "chips": ["Online ordering", "Table booking", "Kitchen view"]}},
    {"href": "/work/talwerk/", "name": "Talwerk Haustechnik", "id": "talwerk",
     "poster": "/assets/work/talwerk/poster.webp", "video": None,
     "de": {"alt": "Website von Talwerk Haustechnik mit Störungsmeldung, Auftragsstatus und Heizungsschema",
            "tag": "Konzept · Handwerk", "t": "Service-Anfrage & Auftragsstatus",
            "p": "Störung mit Foto melden, Zeitfenster wählen, Auftragsnummer bekommen. Das Büro plant mit einem Klick ein, und die Kundschaft sieht den Status, ohne anzurufen.",
            "built": ["Anfrage in vier Schritten mit Dringlichkeit, Fotos und Zeitfenster",
                      "Auftragsstatus per Nummer, vom Eingang bis zur Rechnung",
                      "Disposition fürs Büro: Eingang und Wochenplan pro Techniker",
                      "Richtpreis-Rechner für einen neuen Boiler"],
            "chips": ["Anfrage-Formular", "Status-Tracking", "Einsatzplanung"]},
     "en": {"alt": "Talwerk Haustechnik website with fault reporting, job status and a heating diagram",
            "tag": "Concept · Trades", "t": "Service requests & job status",
            "p": "Report a fault with a photo, pick a time window, get a job number. The office schedules it in one click, and the customer sees the status without calling.",
            "built": ["Four-step request with urgency, photos and a time window",
                      "Job status by number, from request to invoice",
                      "Scheduling board for the office: inbox and week plan per technician",
                      "Price guide calculator for a new boiler"],
            "chips": ["Request form", "Status tracking", "Job scheduling"]}},
    {"href": "/work/nera/", "name": "Studio Nera", "id": "nera",
     "poster": "/assets/work/nera/poster.webp", "video": None,
     "de": {"alt": "Website von Studio Nera mit Nageldesign-Konfigurator und Vorschau der lackierten Nägel",
            "tag": "Konzept · Nails & Beauty", "t": "Look-Konfigurator & Terminanfrage",
            "p": "Form, Länge, Farbe und Finish wählen und live sehen. Preis und Dauer rechnen mit, und die Anfrage per WhatsApp ist schon fertig geschrieben.",
            "built": ["Live-Vorschau des Looks, gezeichnet im Browser",
                      "Preis und Dauer rechnen bei jeder Änderung mit",
                      "Freie Zeiten passend zur Dauer, Anfrage per WhatsApp, SMS oder E-Mail",
                      "Studio-Ansicht: Anfragen mit Vorschau bestätigen, Tagesplan"],
            "chips": ["Konfigurator", "Terminanfrage", "WhatsApp"]},
     "en": {"alt": "Studio Nera website with a nail design configurator and a preview of the painted nails",
            "tag": "Concept · Nails & beauty", "t": "Look designer & booking request",
            "p": "Pick the shape, length, colour and finish and see it live. Price and time update as you go, and the WhatsApp request is already written.",
            "built": ["Live preview of the look, drawn in the browser",
                      "Price and time update with every change",
                      "Free times matched to the length, request by WhatsApp, text or email",
                      "Studio view: confirm requests with a preview, day plan"],
            "chips": ["Designer", "Booking request", "WhatsApp"]}},
]

# Projects page (/projekte/, /en/projects/)
PROJECTS_PAGE = {
    "de": {"title": "Projekte & Konzept-Demos | xcode", "desc": "Konzept-Demos von xcode: Scroll-Story, Online-Terminbuchung, Online-Bestellung, Service-Anfragen und Look-Konfigurator. Zum Öffnen und Ausprobieren.",
           "eyebrow": "Projekte", "h1": "Zum Anklicken, nicht nur zum Anschauen.",
           "lead": "Hier zeige ich, was ich baue. Jede Demo läuft im Browser: öffnen, durchklicken, auf dem Handy ausprobieren. Zu jedem Projekt steht, was gebaut wurde.",
           "note": "Die Marken in den Demos sind erfunden. Es sind keine Kundenprojekte.",
           "built_h": "Was gebaut wurde", "status": "Konzept-Demo", "open": "Demo öffnen",
           "cta_h2": "Soll Ihr Projekt das nächste sein?", "cta_p": "Erzählen Sie mir, was Ihr Betrieb braucht. Im Erstgespräch klären wir, was sinnvoll ist und was es kostet."},
    "en": {"title": "Projects & Concept Demos | xcode", "desc": "Concept demos by xcode: scroll story, online booking, online ordering, service requests and a look designer. Open them and try them out.",
           "eyebrow": "Projects", "h1": "Made to be clicked, not just looked at.",
           "lead": "This is where I show what I build. Every demo runs in the browser: open it, click through, try it on your phone. Each project lists what was built.",
           "note": "The brands in the demos are made up. These are not client projects.",
           "built_h": "What was built", "status": "Concept demo", "open": "Open demo",
           "cta_h2": "Should your project be next?", "cta_p": "Tell me what your business needs. In a first call we work out what makes sense and what it costs."},
}

# Services overview page (/leistungen/, /en/services/); the use-case grid also appears on the homepage
SVC_PAGE = {
    "de": {"title": "Leistungen: IT, Websites, Software & Automatisierung | xcode",
           "desc": "Alle Leistungen von xcode im Überblick: IT-Support, Webentwicklung, Apps & Software und Automatisierung für Unternehmen in Liechtenstein und im Rheintal.",
           "eyebrow": "Leistungen", "h1": "Von der Büro-IT bis zur eigenen Software.",
           "lead": "Vier Bereiche, ein Ansprechpartner. Sie können einzelne Leistungen buchen oder alles aus einer Hand, so wie es für Ihren Betrieb passt.",
           "uc_eyebrow": "Beispiele", "uc_h2": "Was ich für Sie bauen kann.",
           "uc_lead": "Typische Lösungen für kleine und mittlere Betriebe. Ihr Fall ist nicht dabei? Dann sprechen wir darüber.",
           "uc": [("web", "Online-Terminbuchung", "Kundschaft bucht selbst, freie Zeiten kommen direkt aus Ihrem Kalender."),
                  ("app", "Kundenportal", "Status, Dokumente und Rechnungen an einem Ort, mit eigenem Login."),
                  ("app", "Interne Tools statt Excel", "Aufträge, Stunden oder Lager in einer App, die zu Ihren Abläufen passt."),
                  ("web", "Bestellen & Reservieren", "Tische, Abholung oder Lieferung online, ohne Provision an eine Plattform."),
                  ("app", "Dashboards", "Die wichtigsten Zahlen Ihres Betriebs auf einen Blick, automatisch aktuell."),
                  ("auto", "Offerten & Rechnungen", "Aus der Anfrage wird ein Entwurf, Sie prüfen und geben frei."),
                  ("auto", "KI-Helfer mit Freigabe", "E-Mails sortieren, Texte vorschlagen, Daten erfassen, immer mit Ihrer Kontrolle."),
                  ("it", "Büro-IT & Microsoft 365", "Konten, Geräte und Backups, eingerichtet und betreut.")],
           "uc_other": "Etwas anderes im Kopf?", "uc_other_p": "Beschreiben Sie kurz, was Sie vorhaben.",
           "duo_eyebrow": "Zusammenarbeit", "duo_h2": "Einzeln oder als Ganzes.",
           "duo": [("Einzelne Leistung", "Eine Website, ein Tool oder nur die IT-Betreuung: Sie starten mit dem, was gerade am wichtigsten ist."),
                   ("Alles aus einer Hand", "Website, Buchung, Büro-IT und Automatisierung greifen ineinander, und Sie haben für alles dieselbe Ansprechperson.")],
           "see": "Zur Leistung"},
    "en": {"title": "Services: IT, Websites, Software & Automation | xcode",
           "desc": "All xcode services at a glance: IT support, web development, apps & software and automation for businesses in Liechtenstein and the Rhine valley.",
           "eyebrow": "Services", "h1": "From office IT to your own software.",
           "lead": "Four areas, one point of contact. Book a single service or everything together, whichever suits your business.",
           "uc_eyebrow": "Examples", "uc_h2": "What I can build for you.",
           "uc_lead": "Typical solutions for small and medium-sized businesses. Yours is not listed? Let's talk about it.",
           "uc": [("web", "Online booking", "Customers book themselves, with free times taken straight from your calendar."),
                  ("app", "Client portal", "Status, documents and invoices in one place, with a personal login."),
                  ("app", "Internal tools, not spreadsheets", "Jobs, hours or stock in an app that fits the way you work."),
                  ("web", "Ordering & reservations", "Tables, pick-up or delivery online, with no commission to a platform."),
                  ("app", "Dashboards", "Your key business figures at a glance, always up to date."),
                  ("auto", "Quotes & invoices", "An enquiry becomes a draft; you check it and approve."),
                  ("auto", "AI helpers with approval", "Sorting emails, suggesting replies, capturing data, always under your control."),
                  ("it", "Office IT & Microsoft 365", "Accounts, devices and backups, set up and looked after.")],
           "uc_other": "Something else in mind?", "uc_other_p": "Describe briefly what you are planning.",
           "duo_eyebrow": "Working together", "duo_h2": "One piece, or the whole thing.",
           "duo": [("A single service", "A website, one tool or just IT support: start with whatever matters most right now."),
                   ("Everything in one place", "Website, booking, office IT and automation work together, with the same contact person for all of it.")],
           "see": "See service"},
}
