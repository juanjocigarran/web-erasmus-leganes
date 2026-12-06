"""Sección «Servicios para estudiantes»: necesidades administrativas y servicios de Cigarrán Abogados.

Fuente principal: corpus de extranjería de Cigarrán Abogados (versión 06/12/2026, verificado en el BOE)
y páginas oficiales citadas en cada página. Cifras normativas, no honorarios.
Se llama desde build.py: servicios.build(lang, B), con B = módulo build.
"""

SLUGS = {
    'services': ('student-legal-services/', 'servicios-estudiantes/', 'servizi-studenti/'),
    'degree': ('student-legal-services/legalise-spanish-degree/', 'servicios-estudiantes/legalizar-titulo-universitario/', 'servizi-studenti/legalizzare-titolo-universitario/'),
    'studyvisa': ('student-legal-services/student-visa-tie/', 'servicios-estudiantes/estancia-estudios-tie/', 'servizi-studenti/soggiorno-studio-tie/'),
    'after': ('student-legal-services/stay-after-graduation/', 'servicios-estudiantes/quedarse-tras-los-estudios/', 'servizi-studenti/restare-dopo-la-laurea/'),
}
NAVL = {
    'services': ('Legal help', 'Ayuda legal', 'Assistenza legale'),
    'degree': ('Legalise your degree', 'Legalizar tu título', 'Legalizzare il titolo'),
    'studyvisa': ('Student visa and TIE', 'Estancia por estudios y TIE', 'Soggiorno per studio e TIE'),
    'after': ('Staying after graduation', 'Quedarse tras los estudios', 'Restare dopo la laurea'),
}
FIRM = {'name': 'Cigarrán Abogados', 'legal': 'Cigarrán Abogados, S.L.', 'nif': 'B84520113', 'street': 'C/ Vallehermoso, 15, principal', 'zip': '28015', 'city': 'Madrid',
        'email': 'info@cigarran.com', 'phone': '+34913558515', 'phone_label': '+34 913 558 515', 'web': 'https://cigarran.com'}

SRC_CORPUS = [('LO 4/2000', 'https://www.boe.es/buscar/act.php?id=BOE-A-2000-544'), ('RD 1155/2024', 'https://www.boe.es/buscar/act.php?id=BOE-A-2024-24099'),
              ('Orden PJC/617/2025', 'https://www.boe.es/buscar/act.php?id=BOE-A-2025-12056')]


def build(lang, B):
    T, url, page, src, e, SITE = B.T, B.url, B.page, B.src, B.e, B.SITE
    t = lambda en, es, it: T(lang, en, es, it)
    D = SITE['domain']
    home = url('home', lang)
    C = lambda *ks: [(B.L(B.NAVL['home'], lang), home)] + [(B.L(B.NAVL[k], lang), url(k, lang)) for k in ks]

    firm = {"@type": "LegalService", "@id": D + '/#cigarran', "name": FIRM['name'], "legalName": FIRM['legal'], "taxID": FIRM['nif'], "url": FIRM['web'],
            "email": FIRM['email'], "telephone": FIRM['phone'], "knowsLanguage": ["en", "es"],
            "address": {"@type": "PostalAddress", "streetAddress": FIRM['street'], "postalCode": FIRM['zip'], "addressLocality": FIRM['city'], "addressRegion": "Comunidad de Madrid", "addressCountry": "ES"},
            "areaServed": [{"@type": "City", "name": "Leganés"}, {"@type": "AdministrativeArea", "name": "Comunidad de Madrid"}, {"@type": "Country", "name": "España"}]}
    aud = {"@type": "EducationalAudience", "educationalRole": "student"}

    def service(key, name, desc, stype):
        return {"@type": "Service", "@id": D + url(key, lang) + '#service', "name": name, "description": desc, "serviceType": stype,
                "provider": {"@id": D + '/#cigarran'}, "audience": aud, "areaServed": firm['areaServed'], "url": D + url(key, lang), "inLanguage": lang}

    def table(head, rows):
        h = '<div class="scroll"><table class="stack"><thead><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr></thead><tbody>'
        for r in rows:
            h += '<tr>' + ''.join(f'<td data-l="{e(head[i])}">{c}</td>' for i, c in enumerate(r)) + '</tr>'
        return h + '</tbody></table></div>'

    def box(topic):
        subj = {'en': 'Student enquiry: ', 'es': 'Consulta de estudiante: ', 'it': 'Richiesta studente: '}[lang] + topic
        return f'''<div class="panel"><h2 style="font-size:24px">{t("Ask Cigarrán Abogados","Consulta con Cigarrán Abogados","Chiedi a Cigarrán Abogados")}</h2>
<p>{t("Law firm in Madrid. Tell us your nationality, your programme at UC3M, the dates of your stay and what you need. We reply in English and Spanish with the steps and a written quote before any work starts.",
      "Despacho de abogados en Madrid. Indícanos tu nacionalidad, tus estudios en la UC3M, las fechas de tu estancia y qué necesitas. Respondemos en inglés y español con los pasos y un presupuesto por escrito antes de empezar.",
      "Studio legale a Madrid. Indicaci la tua nazionalità, il tuo corso alla UC3M, le date del soggiorno e di cosa hai bisogno. Rispondiamo in inglese e spagnolo con i passi e un preventivo scritto prima di iniziare.")}</p>
<p><a class="btn red" href="mailto:{FIRM['email']}?subject={e(subj)}">{FIRM['email']}</a> <a class="btn ink" href="tel:{FIRM['phone']}">{FIRM['phone_label']}</a></p>
<p class="src">{t("We answer in English and Spanish. Fees are quoted case by case; nothing here is a fee.","Atendemos en inglés y español. Los honorarios se presupuestan en cada caso; las cifras de esta web no son honorarios.","Rispondiamo in inglese e spagnolo, non in italiano. Gli onorari si quotano caso per caso; le cifre di questo sito non sono onorari.")}</p></div>'''

    disclaimer = f'''<p class="note">{t("General information checked against the BOE and official sources on 6 December 2026. It is not legal advice for your case, and no outcome can be guaranteed: the authorities decide and may ask for more documents. Official amounts change; check them before paying.",
        "Información general contrastada con el BOE y fuentes oficiales a 6 de diciembre de 2026. No es asesoramiento para tu caso concreto ni puede garantizarse el resultado: resuelve la Administración, que puede pedir más documentación. Las cifras oficiales cambian; compruébalas antes de pagar.",
        "Informazioni generali verificate sul BOE e su fonti ufficiali al 6 dicembre 2026. Non sono una consulenza sul tuo caso e nessun esito può essere garantito: decide l’Amministrazione, che può chiedere altri documenti. Gli importi ufficiali cambiano; verificali prima di pagare.")}</p>'''

    def related(cur):
        ks = [k for k in ('services', 'degree', 'studyvisa', 'after') if k != cur]
        return '<div class="band"><div class="wrap"><h2>' + t('Related guides', 'Guías relacionadas', 'Guide correlate') + '</h2><div class="grid">' + ''.join(
            f'<a class="tile" href="{url(k, lang)}"><h3>{B.L(NAVL[k], lang)}</h3></a>' for k in ks) + f'<a class="tile" href="{url("paperwork", lang)}"><h3>{B.L(B.NAVL["paperwork"], lang)}</h3></a></div></div></div>'

    # ================= HUB =================
    needs = [
        (t('Before you arrive', 'Antes de llegar', 'Prima di arrivare'),
         t('Non-EU students: long-stay student visa at the Spanish consulate, at least 2 months before classes start. Everyone: apostille or legalise and translate the foreign documents you will need in Spain.',
           'Estudiantes de fuera de la UE: visado de estudios en el consulado español, al menos 2 meses antes del inicio de las clases. Todos: apostillar o legalizar y traducir los documentos extranjeros que vayas a necesitar en España.',
           'Studenti extra UE: visto per studio presso il consolato spagnolo, almeno 2 mesi prima dell’inizio delle lezioni. Tutti: apostille o legalizzazione e traduzione dei documenti stranieri che servono in Spagna.'),
         f'<a href="{url("studyvisa", lang)}">{B.L(NAVL["studyvisa"], lang)}</a>'),
        (t('First month', 'Primer mes', 'Primo mese'),
         t('Padrón at Leganés town hall. Non-EU students staying over 6 months: TIE card in person at the police within 1 month. Your NIE number comes with the visa or the EU certificate.',
           'Padrón en el Ayuntamiento de Leganés. Estudiantes de fuera de la UE con estancia de más de 6 meses: TIE en persona en la policía en el plazo de 1 mes. El número NIE llega con el visado o con el certificado UE.',
           'Padrón al Comune di Leganés. Studenti extra UE con soggiorno superiore a 6 mesi: TIE di persona alla polizia entro 1 mese. Il numero NIE arriva con il visto o con il certificato UE.'),
         f'<a href="{url("paperwork", lang)}">{B.L(B.NAVL["paperwork"], lang)}</a>'),
        (t('First 3 months · EU', 'Primeros 3 meses · UE', 'Primi 3 mesi · UE'),
         t('EU, EEA and Swiss students staying over 3 months register at the Central Register of Foreigners (form EX-18, fee €12) and receive the green certificate with their NIE.',
           'Los estudiantes de la UE, del EEE y de Suiza que se quedan más de 3 meses se inscriben en el Registro Central de Extranjeros (formulario EX-18, tasa de 12 €) y reciben el certificado verde con su NIE.',
           'Gli studenti UE, SEE e svizzeri che restano più di 3 mesi si iscrivono al Registro Centrale degli Stranieri (modulo EX-18, tassa di 12 €) e ricevono il certificato verde con il NIE.'),
         f'<a href="{url("paperwork", lang)}">{B.L(B.NAVL["paperwork"], lang)}</a>'),
        (t('During your studies', 'Durante los estudios', 'Durante gli studi'),
         t('Non-EU: work up to 30 hours a week, prove enrolment each year and apply to extend your stay in the 2 months before it expires.',
           'Fuera de la UE: trabajar hasta 30 horas semanales, acreditar la matrícula cada curso y pedir la prórroga en los 2 meses anteriores al vencimiento.',
           'Extra UE: lavorare fino a 30 ore settimanali, dimostrare l’iscrizione ogni anno e chiedere la proroga nei 2 mesi prima della scadenza.'),
         f'<a href="{url("studyvisa", lang)}">{B.L(NAVL["studyvisa"], lang)}</a>'),
        (t('When you finish', 'Al terminar', 'Alla fine'),
         t('Legalise your UC3M degree for use in your country, or stay in Spain to work or look for a job without going home for a new visa.',
           'Legalizar tu título de la UC3M para usarlo en tu país, o quedarte en España a trabajar o a buscar empleo sin volver a pedir visado.',
           'Legalizzare il titolo della UC3M per usarlo nel tuo paese, oppure restare in Spagna a lavorare o cercare lavoro senza tornare a chiedere un visto.'),
         f'<a href="{url("degree", lang)}">{B.L(NAVL["degree"], lang)}</a> · <a href="{url("after", lang)}">{B.L(NAVL["after"], lang)}</a>'),
    ]
    svc = [
        (t('Legalisation and apostille of UC3M degrees', 'Legalización y apostilla de títulos de la UC3M', 'Legalizzazione e apostille dei titoli UC3M'),
         t('We take your degree, transcript or Diploma Supplement through the Ministry of Universities and the apostille or the consular chain, also when you have already left Spain.',
           'Llevamos tu título, certificado académico o Suplemento Europeo al Título por el Ministerio de Universidades y la apostilla o la cadena consular, también si ya has salido de España.',
           'Portiamo il tuo titolo, certificato accademico o Diploma Supplement attraverso il Ministero delle Università e l’apostille o la catena consolare, anche se hai già lasciato la Spagna.'), 'degree'),
        (t('Student stay permit from Spain and its extension', 'Estancia por estudios desde España y su prórroga', 'Soggiorno per studio dalla Spagna e proroga'),
         t('Application from Spain if you are already here legally, file review before your consulate appointment, extensions, and family members.',
           'Solicitud desde España si ya estás aquí de forma regular, revisión del expediente antes de la cita consular, prórrogas y familiares.',
           'Domanda dalla Spagna se sei già qui regolarmente, revisione della pratica prima dell’appuntamento consolare, proroghe e familiari.'), 'studyvisa'),
        (t('TIE, NIE and certificates', 'TIE, NIE y certificados', 'TIE, NIE e certificati'),
         t('Which card or number you need, forms and fees, and NIE or resident and non-resident certificates when a bank, notary or employer asks for them.',
           'Qué tarjeta o número necesitas, formularios y tasas, y NIE o certificados de residente y de no residente cuando te los pida un banco, un notario o una empresa.',
           'Quale tessera o numero ti serve, moduli e tasse, e NIE o certificati di residente e non residente quando li chiede una banca, un notaio o un datore di lavoro.'), 'studyvisa'),
        (t('Residence and work after your degree', 'Residencia y trabajo al terminar', 'Residenza e lavoro dopo la laurea'),
         t('Switch from student status to residence and work, self-employment or the 24-month job-search permit, within the deadlines.',
           'Paso de la estancia por estudios a residencia y trabajo, cuenta propia o residencia de 24 meses para buscar empleo, dentro de plazo.',
           'Passaggio dal soggiorno per studio a residenza e lavoro, lavoro autonomo o permesso di 24 mesi per cercare lavoro, entro i termini.'), 'after'),
        (t('Foreign documents and degrees for Spain', 'Documentos y títulos extranjeros para España', 'Documenti e titoli stranieri per la Spagna'),
         t('Apostille and sworn translation of your home documents, and equivalence or homologation of a foreign degree under the new Royal Decree 1074/2026.',
           'Apostilla y traducción jurada de tus documentos de origen, y equivalencia u homologación de un título extranjero con el nuevo Real Decreto 1074/2026.',
           'Apostille e traduzione giurata dei documenti di origine, ed equivalenza od omologazione di un titolo straniero con il nuovo Real Decreto 1074/2026.'), 'degree'),
        (t('Refusals and appeals', 'Denegaciones y recursos', 'Dinieghi e ricorsi'),
         t('If a visa, permit or extension is refused, we review the decision and the deadline to challenge it.',
           'Si te deniegan un visado, una autorización o una prórroga, revisamos la resolución y el plazo para recurrirla.',
           'Se ti negano un visto, un permesso o una proroga, esaminiamo il provvedimento e il termine per impugnarlo.'), None),
    ]
    ids = [(t('NIE', 'NIE', 'NIE'), t('A personal number, for life. Not a permit.', 'Un número personal, para toda la vida. No es un permiso.', 'Un numero personale, per sempre. Non è un permesso.'),
            t('Everyone dealing with Spain. Students get it with the visa or the EU certificate; it is also your tax number.', 'Todo extranjero que se relaciona con España. El estudiante lo recibe con el visado o el certificado UE; es también su número fiscal.', 'Ogni straniero che ha rapporti con la Spagna. Lo studente lo riceve con il visto o il certificato UE; è anche il suo codice fiscale.')),
           (t('TIE', 'TIE', 'TIE'), t('Physical card that proves your legal status; the “student card” in immigration terms.', 'Tarjeta física que acredita tu situación legal; es la «tarjeta de estudiante» en extranjería.', 'Tessera fisica che prova la tua situazione legale; è la «tessera dello studente» in materia di immigrazione.'),
            t('Non-EU students staying over 6 months. Apply in person within 1 month; first card €16.08, extension €19.30.', 'Estudiantes de fuera de la UE con estancia de más de 6 meses. En persona, en 1 mes; primera tarjeta 16,08 €, prórroga 19,30 €.', 'Studenti extra UE con soggiorno superiore a 6 mesi. Di persona, entro 1 mese; prima tessera 16,08 €, proroga 19,30 €.')),
           (t('EU registration certificate', 'Certificado de registro UE', 'Certificato di registrazione UE'), t('Green certificate with your NIE.', 'Certificado verde con tu NIE.', 'Certificato verde con il NIE.'),
            t('EU, EEA and Swiss citizens staying over 3 months. Fee €12.', 'Ciudadanos de la UE, del EEE y de Suiza que se quedan más de 3 meses. Tasa de 12 €.', 'Cittadini UE, SEE e svizzeri che restano più di 3 mesi. Tassa di 12 €.'))]
    body = f'''<div class="band"><div class="wrap"><h2>{t("What you need, and when","Qué necesitas y cuándo","Cosa ti serve e quando")}</h2>
{table([t("When","Cuándo","Quando"), t("What","Qué","Cosa"), t("Guide","Guía","Guida")], needs)}</div></div>
<div class="band soft"><div class="wrap"><h2>{t("How Cigarrán Abogados can help","En qué te puede ayudar Cigarrán Abogados","Come può aiutarti Cigarrán Abogados")}</h2>
<p>{t("These services are provided by Cigarrán Abogados, S.L., a law firm in Madrid, and are separate from renting a room: you can use one without the other.","Estos servicios los presta Cigarrán Abogados, S.L., despacho de abogados de Madrid, y son independientes del alquiler de habitaciones: puedes contratar uno sin el otro.","Questi servizi sono prestati da Cigarrán Abogados, S.L., studio legale di Madrid, e sono indipendenti dall’affitto delle stanze: puoi usare l’uno senza l’altro.")}</p>
<div class="grid">{''.join(f'<{"a" if k else "div"} class="tile"{f" href={chr(34)}{url(k, lang)}{chr(34)}" if k else ""}><h3>{a}</h3><p>{b}</p></{"a" if k else "div"}>' for a, b, k in svc)}</div></div></div>
<div class="band"><div class="wrap cols"><div><h2>{t("NIE, TIE or EU certificate?","¿NIE, TIE o certificado UE?","NIE, TIE o certificato UE?")}</h2>
{table([t("Document","Documento","Documento"), t("What it is","Qué es","Cos’è"), t("Who needs it","Quién lo necesita","Chi ne ha bisogno")], ids)}
{src(lang, SRC_CORPUS + [("Policía Nacional", "https://sede.policia.gob.es/portalCiudadano/_es/tramites_extranjeria_tramite_certificadoregistro_ciudadanoue.php")])}</div>
{box(t("legal help","ayuda legal","assistenza legale"))}</div><div class="wrap">{disclaimer}</div></div>'''
    faqs = [(t('Is the TIE the same as a student card?', '¿La TIE es lo mismo que una tarjeta de estudiante?', 'La TIE è la stessa cosa di una tessera dello studente?'),
             t('In immigration terms, yes: the TIE issued for a study stay is the card that proves you are in Spain legally as a student. Your UC3M university card is a different thing, issued by the university.',
               'En extranjería, sí: la TIE de estancia por estudios es la tarjeta que acredita que estás en España de forma regular como estudiante. El carné universitario de la UC3M es otra cosa y lo expide la universidad.',
               'In materia di immigrazione sì: la TIE per soggiorno di studio è la tessera che prova che sei in Spagna regolarmente come studente. La tessera universitaria UC3M è un’altra cosa e la rilascia l’università.')),
            (t('Do EU Erasmus students need any permit?', '¿Los Erasmus de la UE necesitan algún permiso?', 'Gli studenti Erasmus UE hanno bisogno di un permesso?'),
             t('No visa or permit. If they stay more than 3 months they must register and obtain the EU registration certificate, which carries the NIE.',
               'Ni visado ni autorización. Si se quedan más de 3 meses deben inscribirse y obtener el certificado de registro de ciudadano de la UE, que lleva el NIE.',
               'Né visto né permesso. Se restano più di 3 mesi devono iscriversi e ottenere il certificato di registrazione di cittadino UE, che riporta il NIE.')),
            (t('Can I hire you if I do not rent a room from you?', '¿Puedo contrataros sin alquilar una habitación?', 'Posso rivolgermi a voi senza affittare una stanza?'),
             t('Yes. The legal services are provided by Cigarrán Abogados and do not depend on renting a room.', 'Sí. Los servicios jurídicos los presta Cigarrán Abogados y no dependen del alquiler de una habitación.', 'Sì. I servizi legali sono prestati da Cigarrán Abogados e non dipendono dall’affitto di una stanza.'))]
    title = t('Legal and admin help for international students at UC3M Leganés', 'Ayuda legal y trámites para estudiantes internacionales de la UC3M Leganés', 'Assistenza legale e pratiche per studenti internazionali alla UC3M Leganés')
    desc = t('Visa, TIE, NIE, EU registration, extensions, degree legalisation and apostille, and residence after graduating: what international students need and how Cigarrán Abogados can help.',
             'Visado, TIE, NIE, registro UE, prórrogas, legalización y apostilla de títulos y residencia al terminar: qué necesita el estudiante internacional y en qué le ayuda Cigarrán Abogados.',
             'Visto, TIE, NIE, registrazione UE, proroghe, legalizzazione e apostille dei titoli e residenza dopo la laurea: cosa serve allo studente internazionale e come aiuta Cigarrán Abogados.')
    page('services', lang, title, desc, body + related('services'), crumbs=C('services'), faqs=faqs,
         schema=[firm, service('services', title, desc, t('Immigration and administrative legal services for students', 'Servicios jurídicos de extranjería y trámites para estudiantes', 'Servizi legali di immigrazione e pratiche per studenti'))],
         h1band=(t('Legal and administrative help for international students', 'Ayuda legal y administrativa para estudiantes internacionales', 'Assistenza legale e amministrativa per studenti internazionali'),
                 t('Visa, TIE, NIE, extensions, degree legalisation and staying after graduation, in the order you will need them. Services by Cigarrán Abogados, a Madrid law firm.',
                   'Visado, TIE, NIE, prórrogas, legalización del título y quedarse al terminar, en el orden en que los vas a necesitar. Servicios de Cigarrán Abogados, despacho de Madrid.',
                   'Visto, TIE, NIE, proroghe, legalizzazione del titolo e restare dopo la laurea, nell’ordine in cui ti serviranno. Servizi di Cigarrán Abogados, studio legale di Madrid.')))

    # ================= DEGREE =================
    hague = [(t('1. Ministry of Universities', '1. Ministerio de Universidades', '1. Ministero delle Università'),
              t('Recognition of the signatures on the degree. Free. In person at Paseo de la Castellana 162, Madrid (appointment recommended), at some Government Delegations, or by post with a Spanish return address. Originals only.',
                'Reconocimiento de las firmas del título. Gratuito. En persona en el Paseo de la Castellana 162, Madrid (cita recomendada), en algunas Delegaciones del Gobierno o por correo con dirección de devolución en España. Solo originales.',
                'Riconoscimento delle firme sul titolo. Gratuito. Di persona in Paseo de la Castellana 162, Madrid (appuntamento consigliato), in alcune Delegazioni del Governo o per posta con indirizzo di ritorno in Spagna. Solo originali.')),
             (t('2. Ministry of Justice', '2. Ministerio de Justicia', '2. Ministero della Giustizia'),
              t('Hague Apostille, in person or by post. University documents need a handwritten signature: the electronic apostille does not cover them.',
                'Apostilla de La Haya, en persona o por correo. Los documentos universitarios necesitan firma manuscrita: la apostilla electrónica no los cubre.',
                'Apostille dell’Aia, di persona o per posta. I documenti universitari richiedono firma autografa: l’apostille elettronica non li copre.'))]
    nonhague = [(t('1. Ministry of Universities', '1. Ministerio de Universidades', '1. Ministero delle Università'), t('Signature recognition, as above.', 'Reconocimiento de firmas, como arriba.', 'Riconoscimento delle firme, come sopra.')),
                (t('2. Ministry of Foreign Affairs', '2. Ministerio de Asuntos Exteriores', '2. Ministero degli Affari Esteri'), t('Legalisation, by appointment.', 'Legalización, con cita previa.', 'Legalizzazione, su appuntamento.')),
                (t('3. Consulate of the destination country in Spain', '3. Consulado del país de destino en España', '3. Consolato del paese di destinazione in Spagna'), t('Final legalisation. Each consulate sets its own fee and rules.', 'Legalización final. Cada consulado fija su tasa y sus requisitos.', 'Legalizzazione finale. Ogni consolato stabilisce tassa e requisiti.'))]
    docs_ok = t('Official degree (grado, máster, doctorado) · substitute degree certificate (valid 1 year, with national registry number) · official transcript with the grades of the whole degree · European Diploma Supplement (SET)',
                'Título oficial (grado, máster, doctorado) · certificado supletorio del título (válido 1 año, con número del registro nacional) · certificado académico oficial con las notas de toda la titulación · Suplemento Europeo al Título (SET)',
                'Titolo ufficiale (grado, máster, doctorado) · certificato sostitutivo del titolo (valido 1 anno, con numero del registro nazionale) · certificato accademico ufficiale con i voti dell’intero corso · Diploma Supplement europeo (SET)')
    docs_no = t('University-own degrees (títulos propios), enrolment certificates, partial transcripts, study plans and fee receipts. These go through a notary: the notary recognises the UC3M signatures, the Madrid College of Notaries certifies the notary, and then the apostille or the consular chain follows.',
                'Títulos propios, certificados de matrícula, certificados de estudios parciales, planes de estudio y recibos. Van por vía notarial: el notario reconoce las firmas de la UC3M, el Colegio Notarial de Madrid legitima la del notario y después sigue la apostilla o la cadena consular.',
                'Titoli propri dell’università, certificati di iscrizione, certificati parziali, piani di studio e ricevute. Passano per un notaio: il notaio riconosce le firme della UC3M, il Collegio Notarile di Madrid certifica il notaio e poi segue l’apostille o la catena consolare.')
    body = f'''<div class="band"><div class="wrap cols"><div>
<h2>{t("Which route? It depends on the destination country","¿Qué vía? Depende del país de destino","Quale via? Dipende dal paese di destinazione")}</h2>
<p>{t("Countries in the 1961 Hague Apostille Convention accept a single apostille after the ministry step. Other countries need the full consular chain. Check the list of member states and ask the authority that will receive the document what it requires, including any translation.",
      "Los países del Convenio de La Haya de 1961 aceptan una sola apostilla tras el paso por el ministerio. Los demás exigen la cadena consular completa. Comprueba la lista de Estados parte y pregunta a la autoridad que recibirá el documento qué exige, también si necesita traducción.",
      "I paesi della Convenzione dell’Aia del 1961 accettano una sola apostille dopo il passaggio al ministero. Gli altri richiedono la catena consolare completa. Verifica l’elenco degli Stati parte e chiedi all’autorità che riceverà il documento cosa richiede, anche sulla traduzione.")}</p>
<h3>{t("Hague Convention countries","Países del Convenio de La Haya","Paesi della Convenzione dell’Aia")}</h3>
<div class="tl">{''.join(f'<div><b>{a}</b>{b}</div>' for a, b in hague)}</div>
<h3>{t("Other countries","Resto de países","Altri paesi")}</h3>
<div class="tl">{''.join(f'<div><b>{a}</b>{b}</div>' for a, b in nonhague)}</div>
</div><div>{box(t("degree legalisation","legalización de título","legalizzazione del titolo"))}
<div class="panel" style="margin-top:16px"><h2 style="font-size:24px">{t("What we do","Qué hacemos","Cosa facciamo")}</h2><ul class="clean">
<li>{t("Tell you which route and documents your destination country requires.","Te decimos qué vía y qué documentos exige tu país de destino.","Ti diciamo quale via e quali documenti richiede il tuo paese di destinazione.")}</li>
<li>{t("Handle the ministry, apostille, Foreign Affairs and consulate steps for you, with a power of attorney valid in Spain.","Hacemos por ti los pasos del ministerio, la apostilla, Exteriores y el consulado, con un poder válido en España.","Svolgiamo per te i passaggi di ministero, apostille, Esteri e consolato, con una procura valida in Spagna.")}</li>
<li>{t("Arrange the notarial route for títulos propios and other certificates.","Organizamos la vía notarial para títulos propios y otros certificados.","Organizziamo la via notarile per titoli propri e altri certificati.")}</li>
<li>{t("Send the legalised documents to you abroad once finished.","Te enviamos los documentos legalizados al extranjero al terminar.","Ti spediamo i documenti legalizzati all’estero alla fine.")}</li></ul></div></div></div></div>
<div class="band soft"><div class="wrap cols">
<div class="panel"><h2 style="font-size:24px">{t("Documents the ministry accepts","Documentos que admite el ministerio","Documenti accettati dal ministero")}</h2><p>{docs_ok}</p></div>
<div class="panel"><h2 style="font-size:24px">{t("Documents that go through a notary","Documentos que van por notario","Documenti che passano per un notaio")}</h2><p>{docs_no}</p></div></div></div>
<div class="band"><div class="wrap"><h2>{t("Tips that save weeks","Consejos que ahorran semanas","Consigli che fanno risparmiare settimane")}</h2><ul class="clean">
<li>{t("Do it before you leave Spain if you can: the ministry does not return documents to foreign addresses.","Hazlo antes de salir de España si puedes: el ministerio no devuelve documentos a direcciones del extranjero.","Fallo prima di lasciare la Spagna, se puoi: il ministero non rispedisce documenti a indirizzi esteri.")}</li>
<li>{t("Always originals: no step is done on photocopies. Someone acting for you needs a notarial power valid in Spain.","Siempre originales: ningún paso se hace sobre fotocopias. Quien actúe por ti necesita un poder notarial válido en España.","Sempre originali: nessun passaggio si fa su fotocopie. Chi agisce per te ha bisogno di una procura notarile valida in Spagna.")}</li>
<li>{t("Still waiting for the printed degree? The substitute certificate can be legalised, but it is valid for one year.","¿Aún no tienes el título impreso? Se puede legalizar el certificado supletorio, pero vale un año.","Non hai ancora il titolo stampato? Si può legalizzare il certificato sostitutivo, ma vale un anno.")}</li>
<li>{t("UC3M recommends allowing at least 15 days before you travel.","La UC3M recomienda dejar al menos 15 días antes de viajar.","La UC3M consiglia di lasciare almeno 15 giorni prima di partire.")}</li></ul></div></div>
<div class="band soft"><div class="wrap cols"><div><h2>{t("The other way round: foreign documents and degrees in Spain","Al revés: documentos y títulos extranjeros en España","Al contrario: documenti e titoli stranieri in Spagna")}</h2>
<p>{t("Public documents from your country (birth certificate, criminal record, previous degree) must carry an apostille or consular legalisation and, if not in Spanish, a sworn translation.",
      "Los documentos públicos de tu país (nacimiento, antecedentes penales, título anterior) deben llevar apostilla o legalización consular y, si no están en castellano, traducción jurada.",
      "I documenti pubblici del tuo paese (nascita, casellario giudiziale, titolo precedente) devono avere l’apostille o la legalizzazione consolare e, se non sono in spagnolo, una traduzione giurata.")}</p>
<p>{t("To give a foreign degree official effect in Spain there are two routes: homologation, for regulated professions, and declaration of equivalence to a Spanish level (grado, máster, doctorado), which lets you continue studies at that level or higher. Both are now governed by Royal Decree 1074/2026 of 26 November.",
      "Para dar efectos oficiales en España a un título extranjero hay dos vías: la homologación, para profesiones reguladas, y la declaración de equivalencia a un nivel español (grado, máster, doctorado), que permite seguir estudiando en ese nivel o en uno superior. Ambas se rigen ahora por el Real Decreto 1074/2026, de 26 de noviembre.",
      "Per dare effetto ufficiale in Spagna a un titolo straniero ci sono due vie: l’omologazione, per le professioni regolamentate, e la dichiarazione di equivalenza a un livello spagnolo (grado, máster, doctorado), che permette di proseguire gli studi a quel livello o superiore. Entrambe sono ora regolate dal Real Decreto 1074/2026, del 26 novembre.")}</p></div>
<div>{src(lang, [("Ministerio de Ciencia, Innovación y Universidades", "https://www.ciencia.gob.es/Universidades/Legalizaciones.html"), ("UC3M", "https://uc3m.es/master/estudiante-internacional/legalizacion-titulos-espanoles"), ("Ministerio de Justicia", "https://www.mjusticia.gob.es/ciudadania/tramites/solicitud-apostilla-documentos"), ("RD 1074/2026", "https://www.boe.es/boe/dias/2026/11/28/pdfs/BOE-A-2026-25029.pdf")])}</div></div>
<div class="wrap">{disclaimer}</div></div>'''
    faqs = [(t('How do I legalise my UC3M degree for use abroad?', '¿Cómo legalizo mi título de la UC3M para el extranjero?', 'Come legalizzo il mio titolo UC3M per l’estero?'),
             t('For an official degree: signature recognition at the Ministry of Universities (free), then the Hague Apostille at the Ministry of Justice. For countries outside the Hague Convention, after the ministry come the Ministry of Foreign Affairs and the consulate of the destination country.',
               'Si es un título oficial: reconocimiento de firmas en el Ministerio de Universidades (gratuito) y después apostilla de La Haya en el Ministerio de Justicia. Para países fuera del Convenio de La Haya, tras el ministerio van el Ministerio de Asuntos Exteriores y el consulado del país de destino.',
               'Per un titolo ufficiale: riconoscimento delle firme al Ministero delle Università (gratuito), poi apostille dell’Aia al Ministero della Giustizia. Per i paesi fuori dalla Convenzione dell’Aia, dopo il ministero ci sono il Ministero degli Affari Esteri e il consolato del paese di destinazione.')),
            (t('Can I get an electronic apostille for my degree?', '¿Puedo obtener una apostilla electrónica de mi título?', 'Posso ottenere un’apostille elettronica per il mio titolo?'),
             t('Not at the moment. The Ministry of Justice issues electronic apostilles only for a short list of documents, such as criminal record certificates; university documents need a handwritten signature and are apostilled in person or by post.',
               'Por ahora no. El Ministerio de Justicia solo emite apostilla electrónica para una lista corta de documentos, como el certificado de antecedentes penales; los documentos universitarios necesitan firma manuscrita y se apostillan en persona o por correo.',
               'Per ora no. Il Ministero della Giustizia rilascia l’apostille elettronica solo per un breve elenco di documenti, come il certificato del casellario; i documenti universitari richiedono firma autografa e si apostillano di persona o per posta.')),
            (t('Can someone legalise my degree after I have left Spain?', '¿Puede alguien legalizar mi título cuando ya me he ido de España?', 'Qualcuno può legalizzare il mio titolo dopo che ho lasciato la Spagna?'),
             t('Yes, with the originals and a notarial power of attorney valid in Spain. The ministry only returns documents by post to Spanish addresses, so a representative in Spain is the practical route.',
               'Sí, con los originales y un poder notarial válido en España. El ministerio solo devuelve por correo a direcciones españolas, así que un representante en España es la vía práctica.',
               'Sì, con gli originali e una procura notarile valida in Spagna. Il ministero rispedisce per posta solo a indirizzi spagnoli, quindi un rappresentante in Spagna è la via pratica.'))]
    title = t('Legalise and apostille a UC3M degree for use abroad (2026)', 'Legalizar y apostillar un título de la UC3M para el extranjero (2026)', 'Legalizzare e apostillare un titolo UC3M per l’estero (2026)')
    desc = t('Steps to legalise a Spanish university degree: Ministry of Universities, Hague Apostille or consular chain, documents accepted, notarial route and help from Cigarrán Abogados.',
             'Pasos para legalizar un título universitario español: Ministerio de Universidades, apostilla de La Haya o cadena consular, documentos admitidos, vía notarial y ayuda de Cigarrán Abogados.',
             'Passi per legalizzare un titolo universitario spagnolo: Ministero delle Università, apostille dell’Aia o catena consolare, documenti accettati, via notarile e aiuto di Cigarrán Abogados.')
    page('degree', lang, title, desc, body + related('degree'), crumbs=C('services', 'degree'), faqs=faqs,
         schema=[firm, service('degree', title, desc, t('Legalisation and apostille of academic documents', 'Legalización y apostilla de documentos académicos', 'Legalizzazione e apostille di documenti accademici'))],
         h1band=(t('Legalising your UC3M degree for use abroad', 'Legalizar tu título de la UC3M para usarlo en el extranjero', 'Legalizzare il titolo UC3M per usarlo all’estero'),
                 t('An official UC3M degree goes first to the Ministry of Universities for signature recognition (free). Then it needs a Hague Apostille or, for other countries, legalisation by Foreign Affairs and the destination consulate.',
                   'Un título oficial de la UC3M pasa primero por el Ministerio de Universidades para el reconocimiento de firmas (gratuito). Después necesita la apostilla de La Haya o, para los demás países, la legalización de Exteriores y del consulado de destino.',
                   'Un titolo ufficiale UC3M passa prima dal Ministero delle Università per il riconoscimento delle firme (gratuito). Poi serve l’apostille dell’Aia o, per gli altri paesi, la legalizzazione degli Esteri e del consolato di destinazione.')))

    # ================= STUDY VISA / TIE =================
    req = [t('Admission to a full-time programme at a recognised institution (at least 90% of the credits) and enrolment paid, or paid at your home university in exchange programmes.', 'Admisión en un programa a tiempo completo de un centro reconocido (al menos el 90 % de los créditos) y matrícula pagada, o pagada en la universidad de origen en programas de intercambio.', 'Ammissione a un programma a tempo pieno di un istituto riconosciuto (almeno il 90% dei crediti) e iscrizione pagata, o pagata nell’università di origine nei programmi di scambio.'),
           t('Passport valid for at least 1 year.', 'Pasaporte con al menos 1 año de vigencia.', 'Passaporto valido almeno 1 anno.'),
           t('Means of €600 a month (100% of IPREM) for the whole authorised period, not counting tuition; none needed for yourself if your accommodation is paid in advance for the whole stay. +€450 first family member, +€300 each further one.', 'Medios de 600 € al mes (100 % del IPREM) para todo el periodo, sin contar la matrícula; no hacen falta para ti si el alojamiento está pagado de antemano por toda la estancia. +450 € primer familiar, +300 € cada uno más.', 'Mezzi di 600 € al mese (100% dell’IPREM) per tutto il periodo, esclusa la retta; non servono per te se l’alloggio è pagato in anticipo per tutto il soggiorno. +450 € primo familiare, +300 € ogni altro.'),
           t('Health insurance with an insurer authorised in Spain, cover similar to the public system, for the whole stay. A travel policy is not enough.', 'Seguro de enfermedad con entidad autorizada en España, cobertura similar a la sanidad pública, para toda la estancia. Un seguro de viaje no basta.', 'Assicurazione sanitaria con una compagnia autorizzata in Spagna, copertura simile alla sanità pubblica, per tutto il soggiorno. Una polizza viaggio non basta.'),
           t('Stays over 6 months: criminal record certificates from the countries of residence in the last 5 years, and a medical certificate.', 'Estancias de más de 6 meses: antecedentes penales de los países de residencia de los últimos 5 años y certificado médico.', 'Soggiorni oltre 6 mesi: casellario giudiziale dei paesi di residenza degli ultimi 5 anni e certificato medico.'),
           t('Foreign documents apostilled or legalised and, if not in Spanish, with a sworn translation.', 'Documentos extranjeros apostillados o legalizados y, si no están en castellano, con traducción jurada.', 'Documenti stranieri con apostille o legalizzati e, se non in spagnolo, con traduzione giurata.')]
    fees = [(t('Long-stay (D) visa, at the consulate', 'Visado de larga duración (D), en el consulado', 'Visto di lunga durata (D), al consolato'), '90 €', t('May vary by reciprocity; the consulate confirms it', 'Puede variar por reciprocidad; lo confirma el consulado', 'Può variare per reciprocità; lo conferma il consolato')),
            (t('Initial stay authorisation (790-052)', 'Autorización inicial de estancia (790-052)', 'Autorizzazione iniziale di soggiorno (790-052)'), '10,94 €', t('Holder and each family member', 'Titular y cada familiar', 'Titolare e ogni familiare')),
            (t('Extension of stay (790-052)', 'Prórroga de estancia (790-052)', 'Proroga del soggiorno (790-052)'), '17,49 €', ''),
            (t('TIE, first issue (790-012)', 'TIE, primera concesión (790-012)', 'TIE, primo rilascio (790-012)'), '16,08 €', t('Check at the police site before your appointment', 'Compruébalo en la sede de la Policía antes de la cita', 'Verificalo sul sito della Polizia prima dell’appuntamento')),
            (t('TIE after an extension (790-012)', 'TIE tras una prórroga (790-012)', 'TIE dopo una proroga (790-012)'), '19,30 €', '')]
    if lang == 'en':
        fees = [(a, '€' + b.replace(' €', '').replace(',', '.'), c) for a, b, c in fees]
    rules = [(t('Duration', 'Duración', 'Durata'), t('The official length of your studies. Up to two extensions of up to one year each.', 'La duración oficial de los estudios. Hasta dos prórrogas de un año como máximo.', 'La durata ufficiale degli studi. Fino a due proroghe di massimo un anno.')),
             (t('Work', 'Trabajo', 'Lavoro'), t('Higher-education students may work as employees or self-employed without a separate permit, if compatible with studies and up to 30 hours a week; more than that ends the stay. Only in the Madrid region and neighbouring towns of other regions.', 'El estudiante de estudios superiores puede trabajar por cuenta ajena o propia sin trámite adicional, si es compatible con los estudios y hasta 30 horas semanales; superarlas extingue la estancia. Solo en la Comunidad de Madrid y localidades limítrofes de otras comunidades.', 'Lo studente di istruzione superiore può lavorare come dipendente o autonomo senza permesso separato, se compatibile con gli studi e fino a 30 ore settimanali; oltre, il soggiorno si estingue. Solo nella Comunità di Madrid e nei comuni confinanti di altre regioni.')),
             (t('Each year', 'Cada curso', 'Ogni anno'), t('If the authorisation covers more than one year, prove your enrolment at the start of each academic year.', 'Si la autorización dura más de un año, acredita la matrícula al inicio de cada curso.', 'Se l’autorizzazione dura più di un anno, dimostra l’iscrizione all’inizio di ogni anno accademico.')),
             (t('Extension', 'Prórroga', 'Proroga'), t('Online, in the 2 months before expiry, at the Madrid immigration office. Decision in 1 month; silence means refusal.', 'Por vía electrónica, en los 2 meses anteriores al vencimiento, ante la oficina de extranjería de Madrid. Resolución en 1 mes; el silencio es desestimatorio.', 'Online, nei 2 mesi prima della scadenza, presso l’ufficio immigrazione di Madrid. Decisione in 1 mese; il silenzio equivale a rifiuto.')),
             (t('Family', 'Familia', 'Famiglia'), t('Spouse or partner and children may join you, but they cannot work. Parents are not included.', 'Pueden acompañarte el cónyuge o pareja y los hijos, pero no pueden trabajar. Los padres no están incluidos.', 'Possono accompagnarti coniuge o partner e figli, ma non possono lavorare. I genitori non sono inclusi.'))]
    body = f'''<div class="band"><div class="wrap cols"><div>
<h2>{t("Who needs it","Quién lo necesita","Chi ne ha bisogno")}</h2>
<p>{t("Students who are not citizens of the EU, the EEA or Switzerland and come to study for more than 90 days: for example from Latin America, the United States, the United Kingdom, Türkiye or Serbia. EU students do not need it.",
      "Los estudiantes que no son ciudadanos de la UE, del EEE ni de Suiza y vienen a estudiar más de 90 días: por ejemplo de Latinoamérica, Estados Unidos, el Reino Unido, Turquía o Serbia. Los estudiantes de la UE no lo necesitan.",
      "Gli studenti che non sono cittadini UE, SEE o svizzeri e vengono a studiare per più di 90 giorni: ad esempio dall’America Latina, dagli Stati Uniti, dal Regno Unito, dalla Turchia o dalla Serbia. Gli studenti UE non ne hanno bisogno.")}</p>
<h2>{t("Two ways to apply","Dos formas de pedirlo","Due modi di chiederlo")}</h2>
<div class="tl"><div><b>{t("From abroad","Desde fuera de España","Dall’estero")}</b>{t("At the Spanish consulate for your place of residence, at least 2 months before classes start. The authorisation is answered within 7 days and the visa within 1 month; silence means refusal.","En el consulado español de tu lugar de residencia, al menos 2 meses antes del inicio de las clases. La autorización se responde en 7 días y el visado en 1 mes; el silencio es desfavorable.","Al consolato spagnolo del luogo di residenza, almeno 2 mesi prima dell’inizio delle lezioni. L’autorizzazione riceve risposta in 7 giorni e il visto in 1 mese; il silenzio è sfavorevole.")}</div>
<div><b>{t("From Spain","Desde España","Dalla Spagna")}</b>{t("If you are an adult already in Spain legally, at the Madrid immigration office, 2 months before classes start and before your current status expires. Applying extends your current status until the decision, due within 2 months.","Si eres mayor de edad y ya estás en España de forma regular, ante la oficina de extranjería de Madrid, 2 meses antes del inicio de las clases y antes de que venza tu situación. La solicitud prorroga tu situación hasta que se resuelva, en un plazo de 2 meses.","Se sei maggiorenne e già in Spagna regolarmente, all’ufficio immigrazione di Madrid, 2 mesi prima dell’inizio delle lezioni e prima che scada la tua situazione. La domanda proroga la tua situazione fino alla decisione, entro 2 mesi.")}</div>
<div><b>{t("On arrival: TIE","Al llegar: TIE","All’arrivo: TIE")}</b>{t("If your stay is over 6 months, apply in person for the TIE at the police within 1 month. Book the appointment as soon as you arrive; the padrón is usually requested.","Si tu estancia supera 6 meses, pide en persona la TIE en la policía en el plazo de 1 mes. Pide la cita en cuanto llegues; suelen pedir el padrón.","Se il soggiorno supera 6 mesi, chiedi di persona la TIE alla polizia entro 1 mese. Prenota l’appuntamento appena arrivi; di solito chiedono il padrón.")}</div></div>
</div>{box(t("student stay permit / TIE","estancia por estudios / TIE","soggiorno per studio / TIE"))}</div></div>
<div class="band soft"><div class="wrap cols"><div><h2>{t("Requirements","Requisitos","Requisiti")}</h2><ul class="clean">{''.join(f"<li>{x}</li>" for x in req)}</ul></div>
<div><h2>{t("Official fees","Tasas oficiales","Tasse ufficiali")}</h2>{table([t("Concept","Concepto","Voce"), t("Amount","Importe","Importo"), t("Note","Nota","Nota")], fees)}
<p class="src">{t("IPREM €600 a month, set by Law 31/2022 and applicable while the State budget is extended.","IPREM de 600 € al mes, fijado por la Ley 31/2022 y aplicable mientras se prorroguen los presupuestos.","IPREM di 600 € al mese, fissato dalla Legge 31/2022 e applicabile finché è prorogato il bilancio dello Stato.")}</p></div></div></div>
<div class="band"><div class="wrap"><h2>{t("Rules during your studies","Reglas durante los estudios","Regole durante gli studi")}</h2>{table([t("Topic","Tema","Tema"), t("Rule","Regla","Regola")], rules)}
<h2>{t("What we can do","Qué podemos hacer","Cosa possiamo fare")}</h2><ul class="clean">
<li>{t("Check your file before the consulate appointment: means, insurance, documents and translations.","Revisar tu expediente antes de la cita consular: medios, seguro, documentos y traducciones.","Controllare la pratica prima dell’appuntamento consolare: mezzi, assicurazione, documenti e traduzioni.")}</li>
<li>{t("File the application from Spain, the extension and your family members’ applications.","Presentar la solicitud desde España, la prórroga y las de tus familiares.","Presentare la domanda dalla Spagna, la proroga e quelle dei familiari.")}</li>
<li>{t("Request your NIE or NIE certificates when a bank, notary or employer needs them.","Pedir tu NIE o certificados de NIE cuando te los pida un banco, un notario o una empresa.","Chiedere il NIE o certificati NIE quando li chiede una banca, un notaio o un datore di lavoro.")}</li></ul>
{src(lang, SRC_CORPUS + [("Ministerio de Inclusión", "https://www.inclusion.gob.es/en/web/migraciones/w/estancia-por-estudios"), ("Orden AUC/891/2024", "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2024-17292")])}{disclaimer}</div></div>'''
    faqs = [(t('How much money do I need for a Spanish student visa in 2026?', '¿Cuánto dinero necesito para el visado de estudios en 2026?', 'Quanti soldi servono per il visto per studio in Spagna nel 2026?'),
             t('€600 a month (100% of IPREM) for the whole authorised period, not counting tuition. If your accommodation is paid in advance for the whole stay, you do not need that amount for yourself.',
               '600 € al mes (100 % del IPREM) para todo el periodo autorizado, sin contar la matrícula. Si tienes el alojamiento pagado de antemano por toda la estancia, no necesitas esa cantidad para ti.',
               '600 € al mese (100% dell’IPREM) per tutto il periodo autorizzato, esclusa la retta. Se l’alloggio è pagato in anticipo per tutto il soggiorno, quella cifra non ti serve per te.')),
            (t('Can I work while studying at UC3M?', '¿Puedo trabajar mientras estudio en la UC3M?', 'Posso lavorare mentre studio alla UC3M?'),
             t('With a stay for higher-education studies, yes: up to 30 hours a week, compatible with your studies, without a separate permit. Working more ends the authorisation.',
               'Con estancia por estudios superiores, sí: hasta 30 horas semanales, compatibles con los estudios, sin trámite adicional. Trabajar más extingue la autorización.',
               'Con un soggiorno per studi superiori sì: fino a 30 ore settimanali, compatibili con gli studi, senza permesso separato. Lavorare di più estingue l’autorizzazione.')),
            (t('When do I apply for the TIE?', '¿Cuándo pido la TIE?', 'Quando chiedo la TIE?'),
             t('If your stay is over 6 months, within 1 month of arriving, in person at the police, with form EX-17 and fee 790-012.',
               'Si tu estancia supera 6 meses, en el mes siguiente a tu llegada, en persona en la policía, con el formulario EX-17 y la tasa 790-012.',
               'Se il soggiorno supera 6 mesi, entro 1 mese dall’arrivo, di persona alla polizia, con il modulo EX-17 e la tassa 790-012.'))]
    title = t('Spanish student visa, stay permit and TIE for UC3M (2026)', 'Estancia por estudios y TIE para estudiantes de la UC3M (2026)', 'Visto per studio, soggiorno e TIE per la UC3M (2026)')
    desc = t('Requirements, €600/month means, official fees, TIE within 1 month, work up to 30 hours and extensions for non-EU students at UC3M Leganés, with help from Cigarrán Abogados.',
             'Requisitos, medios de 600 €/mes, tasas, TIE en 1 mes, trabajo hasta 30 horas y prórrogas para estudiantes de fuera de la UE en la UC3M Leganés, con ayuda de Cigarrán Abogados.',
             'Requisiti, mezzi di 600 €/mese, tasse, TIE entro 1 mese, lavoro fino a 30 ore e proroghe per studenti extra UE alla UC3M Leganés, con l’aiuto di Cigarrán Abogados.')
    page('studyvisa', lang, title, desc, body + related('studyvisa'), crumbs=C('services', 'studyvisa'), faqs=faqs,
         schema=[firm, service('studyvisa', title, desc, t('Student visa and stay permit applications', 'Tramitación de estancias por estudios', 'Pratiche di soggiorno per studio'))],
         h1band=(t('Student stay permit and TIE for non-EU students', 'Estancia por estudios y TIE para estudiantes de fuera de la UE', 'Soggiorno per studio e TIE per studenti extra UE'),
                 t('Apply at the consulate at least 2 months before classes, or from Spain if you are already here legally. Once in Leganés, stays over 6 months need the TIE within 1 month.',
                   'Se pide en el consulado al menos 2 meses antes de las clases, o desde España si ya estás aquí de forma regular. Ya en Leganés, las estancias de más de 6 meses necesitan la TIE en 1 mes.',
                   'Si chiede al consolato almeno 2 mesi prima delle lezioni, o dalla Spagna se sei già qui regolarmente. Una volta a Leganés, i soggiorni oltre 6 mesi richiedono la TIE entro 1 mese.')))

    # ================= AFTER =================
    opts = [(t('Residence and work (employee)', 'Residencia y trabajo por cuenta ajena', 'Residenza e lavoro dipendente'),
             t('You have obtained the degree and have a job offer. No labour-market test. Apply 2 months before or up to 3 months after your stay ends or you obtain the degree. A part-time contract must pay at least the full-time minimum wage per year: €17,094 in 2026, €18,004 from 1 Jan 2027.',
               'Has obtenido el título y tienes oferta de empleo. Sin situación nacional de empleo. Se pide en los 2 meses previos o los 3 posteriores al fin de la estancia o a la obtención del título. Un contrato a tiempo parcial debe pagar al menos el SMI anual de jornada completa: 17.094 € en 2026 y 18.004 € desde el 1-1-2027.',
               'Hai ottenuto il titolo e hai un’offerta di lavoro. Senza verifica del mercato del lavoro. Si chiede nei 2 mesi prima o nei 3 dopo la fine del soggiorno o il conseguimento del titolo. Un contratto part-time deve pagare almeno il salario minimo annuo a tempo pieno: 17.094 € nel 2026, 18.004 € dal 1-1-2027.')),
            (t('Residence and self-employment', 'Residencia y trabajo por cuenta propia', 'Residenza e lavoro autonomo'),
             t('Same deadlines, with a viable business project.', 'Mismos plazos, con un proyecto de actividad viable.', 'Stessi termini, con un progetto di attività sostenibile.')),
            (t('24-month job-search or start-up permit', 'Residencia de 24 meses para buscar empleo o emprender', 'Permesso di 24 mesi per cercare lavoro o avviare un’impresa'),
             t('Degree at least at bachelor level (EQF 6). Apply online in the 60 days before or 90 days after your stay expires. Decision in 20 days; silence means approval. Not extendable, and you cannot work under it: when you find a job, you apply for a work permit.',
               'Título de al menos grado (nivel 6 del MEC). Se pide por vía electrónica en los 60 días previos o los 90 posteriores al vencimiento de la estancia. Resolución en 20 días; el silencio es estimatorio. Improrrogable, y con ella no se puede trabajar: al encontrar empleo se pide la autorización de trabajo.',
               'Titolo almeno di livello laurea triennale (EQF 6). Si chiede online nei 60 giorni prima o nei 90 dopo la scadenza del soggiorno. Decisione in 20 giorni; il silenzio vale come accoglimento. Non prorogabile, e non consente di lavorare: trovato il lavoro, si chiede il permesso di lavoro.'))]
    pitfalls = [t('Missing the deadline: outside it you need a new visa from your country.', 'Dejar pasar el plazo: fuera de él hace falta un nuevo visado desde tu país.', 'Perdere il termine: fuori da esso serve un nuovo visto dal tuo paese.'),
                t('Going for the job-search permit when you already have an offer: it does not allow work; the employee route is the right one.', 'Pedir la de búsqueda de empleo teniendo ya una oferta: no permite trabajar; la vía es la de cuenta ajena.', 'Chiedere il permesso di ricerca lavoro avendo già un’offerta: non consente di lavorare; la via giusta è quella del lavoro dipendente.'),
                t('A part-time contract below the annual minimum wage.', 'Un contrato a tiempo parcial por debajo del SMI anual.', 'Un contratto part-time sotto il salario minimo annuo.'),
                t('Having studied on a development-cooperation scholarship: it closes the direct switch to residence and work.', 'Haber estudiado con beca de cooperación al desarrollo: cierra el paso directo a residencia y trabajo.', 'Aver studiato con una borsa di cooperazione allo sviluppo: chiude il passaggio diretto a residenza e lavoro.'),
                t('Having worked more than 30 hours a week during your studies.', 'Haber trabajado más de 30 horas semanales durante los estudios.', 'Aver lavorato più di 30 ore settimanali durante gli studi.')]
    body = f'''<div class="band"><div class="wrap cols"><div><h2>{t("Your options","Tus opciones","Le tue opzioni")}</h2>
<div class="tl">{''.join(f'<div><b>{a}</b>{b}</div>' for a, b in opts)}</div>
<p>{t("The switch to residence and work lasts one year, counts as a renewed permit and takes effect when you register with Social Security; then you apply for a new TIE within one month. Family members who lived with you as a student can follow.",
      "La residencia y trabajo concedida dura un año, tiene efectos de autorización renovada y es eficaz con el alta en la Seguridad Social; después se pide la nueva TIE en un mes. Los familiares que convivían contigo como estudiante pueden seguirte.",
      "La residenza e lavoro concessa dura un anno, vale come permesso rinnovato ed è efficace con l’iscrizione alla Seguridad Social; poi si chiede la nuova TIE entro un mese. I familiari che vivevano con te da studente possono seguirti.")}</p></div>
{box(t("residence after graduation","residencia al terminar","residenza dopo la laurea"))}</div></div>
<div class="band soft"><div class="wrap cols"><div><h2>{t("Mistakes that close the door","Errores que cierran la puerta","Errori che chiudono la porta")}</h2><ul class="clean">{''.join(f"<li>{x}</li>" for x in pitfalls)}</ul></div>
<div><h2>{t("What we can do","Qué podemos hacer","Cosa possiamo fare")}</h2><p>{t("Plan the switch from your first year, check the job offer and contract against the requirements, and file the application within the deadline. Tax and employment advice can be added on request.",
      "Planificar el paso desde el primer curso, revisar la oferta y el contrato frente a los requisitos y presentar la solicitud en plazo. El asesoramiento fiscal y laboral se puede añadir si lo pides.",
      "Pianificare il passaggio dal primo anno, verificare l’offerta e il contratto rispetto ai requisiti e presentare la domanda entro il termine. La consulenza fiscale e del lavoro si può aggiungere su richiesta.")}</p>
{src(lang, SRC_CORPUS + [("Ley 14/2013, DA 17.ª", "https://www.boe.es/buscar/act.php?id=BOE-A-2013-10074"), ("RD 126/2026 (SMI)", "https://www.boe.es/buscar/act.php?id=BOE-A-2026-3815"), ("RD 1013/2026 (SMI 2027)", "https://www.boe.es/buscar/act.php?id=BOE-A-2026-24189")])}</div></div>
<div class="wrap">{disclaimer}</div></div>'''
    faqs = [(t('Can I stay in Spain after finishing my degree at UC3M?', '¿Puedo quedarme en España al terminar mis estudios en la UC3M?', 'Posso restare in Spagna dopo la laurea alla UC3M?'),
             t('Yes, without a new visa, if you apply within the deadlines: residence and work (2 months before to 3 months after the end of your stay or obtaining the degree), or the 24-month job-search permit (60 days before to 90 days after expiry).',
               'Sí, sin nuevo visado, si lo pides en plazo: residencia y trabajo (de 2 meses antes a 3 meses después del fin de la estancia o de obtener el título) o residencia de 24 meses para buscar empleo (de 60 días antes a 90 días después del vencimiento).',
               'Sì, senza nuovo visto, se fai domanda nei termini: residenza e lavoro (da 2 mesi prima a 3 mesi dopo la fine del soggiorno o il titolo) o permesso di 24 mesi per cercare lavoro (da 60 giorni prima a 90 giorni dopo la scadenza).')),
            (t('Can I work with the job-search permit?', '¿Puedo trabajar con la residencia para buscar empleo?', 'Posso lavorare con il permesso per cercare lavoro?'),
             t('No, according to the official information sheets. When you find a job you apply for the corresponding work permit; if you already have an offer, go directly for residence and work.',
               'No, según las hojas informativas oficiales. Al encontrar empleo se pide la autorización de trabajo correspondiente; si ya tienes oferta, ve directamente a residencia y trabajo.',
               'No, secondo le schede informative ufficiali. Trovato il lavoro, si chiede il relativo permesso; se hai già un’offerta, passa direttamente a residenza e lavoro.'))]
    title = t('Staying in Spain after graduating from UC3M: work and job-search permits', 'Quedarse en España al terminar en la UC3M: trabajo y búsqueda de empleo', 'Restare in Spagna dopo la laurea alla UC3M: lavoro e ricerca di lavoro')
    desc = t('Switch from student stay to residence and work or the 24-month job-search permit: deadlines, minimum salary for part-time contracts and common mistakes, with help from Cigarrán Abogados.',
             'Paso de la estancia por estudios a residencia y trabajo o a la residencia de 24 meses para buscar empleo: plazos, salario mínimo en contratos a tiempo parcial y errores frecuentes, con ayuda de Cigarrán Abogados.',
             'Passaggio dal soggiorno per studio a residenza e lavoro o al permesso di 24 mesi per cercare lavoro: termini, salario minimo nei contratti part-time ed errori frequenti, con l’aiuto di Cigarrán Abogados.')
    page('after', lang, title, desc, body + related('after'), crumbs=C('services', 'after'), faqs=faqs,
         schema=[firm, service('after', title, desc, t('Residence and work permits after studies', 'Autorizaciones de residencia y trabajo tras los estudios', 'Permessi di residenza e lavoro dopo gli studi'))],
         h1band=(t('Staying in Spain after your degree', 'Quedarte en España al terminar tus estudios', 'Restare in Spagna dopo la laurea'),
                 t('Non-EU graduates can switch to residence and work, or to a 24-month job-search permit, without a new visa, but only within short deadlines around the end of their stay.',
                   'Los titulados de fuera de la UE pueden pasar a residencia y trabajo, o a una residencia de 24 meses para buscar empleo, sin nuevo visado, pero solo dentro de plazos cortos en torno al fin de la estancia.',
                   'I laureati extra UE possono passare a residenza e lavoro, o a un permesso di 24 mesi per cercare lavoro, senza nuovo visto, ma solo entro termini brevi intorno alla fine del soggiorno.')))
