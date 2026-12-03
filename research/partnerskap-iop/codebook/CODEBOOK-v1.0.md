# IOP Codebook 1.0

**Metodversion 1.0 – G1-GODKÄND för intern analys.** 2026-12-03. Underordnad IOP-AF 1.0 (oförändrat). Ersätter kodschema 0.1 för reviderad intern pilotkodning, godkänd för intern Core-produktion under evidensbegränsningarna. Ingen oberoende granskning har simulerats. Den normativa metodkonstruktionen är originalarbete; den privata empiriska tillämpningen får inte offentliggöras innan gällande gate.

## Kodregister och principer

Den maskinläsbara `CODEBOOK-v1.0.csv` omfattar 120 koder: 105 stabila koder från 0.1 och 15 tillägg. Varje kod har en operationell inklusionsregel och en negativ avgränsning. Gamla kod-ID:n återanvänds aldrig för andra fenomen. Nya koder är analytiska kategorier, inte påstått empiriskt förekommande avtalsord. Inklusionsregeln måste uppfyllas och exklusionsregeln kontrolleras; annars registreras UN/AM eller lämnas kodningen öppen i en kandidatkatalog. Kodning får vara flervärdig. Siffrorna är identifierare, inte rang eller kvalitet.

## Granskning och evidensenhet

U1 partnerskapsfamilj, U2 avtalsversion, U3 källdokument, U4 avsnitt, U5 evidensenhet, U6 kodassertion, U7 relation. Bind alla poster till stabilt version-ID och source_id. En bilaga eller förlängning får inte bli ett nytt oberoende fall. E1 är faktisk ordalydelse med verifierat avgränsat källspan (endast privat och vid tillåtna rättigheter); E2 parafras/normalisering; E3 funktionell eller institutionell tolkning; E4 syntes. Dokumentnivåns strängträff är inte E1-verifierad klausul, och E2/EX innebär inte att det normaliserade ordet förekommer ordagrant. Kodningsassertioner har källspan-ID eller parafras-ID, källstatus, kodversion, aktör, normativ funktion, referent, alternativtolkning och reviewer-status. Dela sammansatta enheter när olika aktörer, regleringsobjekt, normativ funktion, utfallsstatus eller beslutskompetens annars blandas; om exakt E1-gräns inte finns, behåll föräldra-ID och markera analytisk E2-komponent, inte ett rekonstruerat citat. Enhetsgränser kontrolleras mot källan vid intern acceptans; osäkra gränser markeras. Ingen lexikal sammanräkning av alla koder i en passage för en enskild term.

EX = uttryckligt innehåll i läst relevant text; IM = tolkad funktion; PA = partiell evidens; AM = tvetydigt; CO = motstridigt; ND = specifikt eftersökt och inte identifierat i fullständigt granskad relevant text; UN = otillräcklig/inte granskad; NA = ej tillämpligt. EX avser det belagda påståendet, inte verkställighet eller faktisk praktik. PA/AM/CO får inte förvandlas till EX genom automatisk migrering. Tematiskt urval ensamt räcker inte för ND. Registrera explicit negativ utsaga separat från ND, UN och numeriskt noll. Källa S1–S9 och HARP enligt IOP-AF. S2 i pilot avser officiellt publicerad avtalsordalydelse, inte bekräftad underskrift, laglighet eller genomförande.

Normativ funktion: definierande, prioriterande, förpliktande, möjliggörande, villkorande, exemplifierande, avgränsande, utvecklande, beskrivande. Fältet avser textens funktion; bindande rättslig verkan är inte verifierad. Skilj faktisk modalitet (angiven i källan) från analytisk etikett. Markera historik, mål, exempel, avsikt och förpliktelse även när de står i samma stycke. Om funktion/aktör inte kan hänföras till assertionen används UN eller PA, inte en ärvd precisering. Exakta termer, dokumentträffar, böjnings-/delsträngsträffar och analytiska termer hålls åtskilda.

## Domänspecifika attribut och beslutsregler (CAL-01–14)

| CAL | Regel | Obligatorisk prövning / negativt fall |
|---|---|---|
| 01 | D1: behovsbärare, fenomen, definierande aktör, empirisk grund och beslutsmandat i separata fält; D1.13 för målgruppsavgränsning. | Åldersgräns ensamt är inte behov. Brukarutsaga är inte beslutsmakt. |
| 02 | D2: term + referenttyp + scope. D2.19 intern organisatorisk hemvist. | Rubrik för förvaltningsenhet får inte bli IOP:s reglerade arbetsfält. |
| 03 | D2: separera område, verksamhet, metod, insats, handling, output, leverans och kapacitet (D2.20). | Minsta öppethållande är kapacitet; exempel är inte bindande prestation. |
| 04 | D3: originaletikett, etikettkategori, aktör, relationell position, funktion, ansvar, mandatobjekt och mandatgräns; D3.14–16. | Medskapande ger inte generellt representationsmandat; utskrivningsrätt inom verksamhet är inte tillsyn. |
| 05 | D3/D4: skilj juridisk part, organ, operativ enhet, nätverk, styrorgan, deltagare, adjungerad. | Två nämnder är inte två juridiska kommuner; nätverkets medlemsorganisationer är inte automatiskt avtalsparter. |
| 06 | D4: beslut, initiativ, agenda, beredning, sammankallande, informationsrätt, resurstilldelning, ändring och avslut kodas oberoende; D4.13–14. | Sammankallande = inte automatiskt agendamakt; insyn = inte resursbeslut. |
| 07 | D5: resursobjekt, finansieringsobjekt, kostnadsbärare, belopp, enhet, period, index, villkor, status. | Ingen särskild finansiering = explicit avgränsad negation; inte noll totalkostnad. Okänt belopp UN. |
| 08 | D6: ändringsobjekt, mekanism FK0–5, initiativ/beredning/godkännande, gräns och tid; D6.13–14. | Operativ individanpassning ger inte rätt att ändra avtalet. |
| 09 | D7: resultatnivå, resultatstatus, aktör, uppföljningsobjekt och procedur; D7.13–14. | Rapportering är inte observerat resultat, historiska partsutsagor inte verifierad effekt. |
| 10 | D8: institutionell beteckning D8.15, definition D8.01, val D8.02, integritet D8.16, värdegrund D8.17, normkälla N1–4, lagrum/datum och rättslig verifiering separat. | Avtalsrubrik eller egen legal bedömning är inte domslut. |
| 11 | D4/D7: specificerat åtagande, resursbidrag, rapporteringsobjekt och uppföljningsansvar per aktör, inte ett symmetriindex. | Gemensamt syfte med olika rapportbörda är inte automatiskt ensidigt partnerskap. |
| 12 | Alla: partnerskaps-ID, versions-ID, dokumentrelation, möjlig mallfamilj och faktisk källrelation separat. | Två avtal med samma mall kan vara olika partnerskap; flera versioner är inte oberoende frekvensfall. |
| 13 | Alla: bevara E1–E4, avgränsad evidens och osäkerhet. Logga split/merge/retain/remove/add med ursprungligt ID. | Frånvaro av en kod i ett urval av parafraser är inte ND. |
| 14 | Alla: kandidatord registreras med exakt källform och referent; först därefter bedöms synonymer och nya koder. | Samma ord kan avse olika funktioner; analytisk etikett får inte presenteras som källord. |

## Regler för särskilda attribut

D1: B1–B5 kan samexistera; B0/UN när otillräckligt. Behovsgrund: deltagarutsaga, lokal kartläggning, forskning/extern kunskap som avtalet åberopar, professionell erfarenhet, organisatorisk bedömning, gemensam problemformulering, annan, UN. Ange inte empirin som verifierad bara för att avtalet hänvisar till den. D2: RE01–RE10 från IOP-AF kompletteras med **RE11 kapacitetskrav** och **RE12 organisatorisk hemvist (kontext, inte regleringsobjekt i sig)**. F1–F5 kvarstår; kapacitet särskild dimension CAP, inte F5. Refererad verksamhet, avtalsscope, exempel, framtida ambition, explicit krav och avgränsning åtskiljs. D3: varje rollbärare måste ha actor_id eller UN; funktionsfamiljer får vara flera; relationell position och faktisk behörighet separat. D4: beslutsorgan och beslutets objekt registreras separat; närvaro, yttrande, beredning och beslut får inte sammanfalla utan evidens. D5: amount_state = stated, conditional, bracketed, explicit_no_specific_funding, unknown, not_applicable. Ange bara 0 om källan anger noll för exakt samma mått; inga totalbelopp härleds från frånvaro. D6: FK0 okänt, FK1 nytt avtal, FK2 formell ändring, FK3 gemensam styrning, FK4 gemensam planering, FK5 parts egen operativa diskretion. Flera möjliga per objekt; inte ordinalskala. D7: result_status = intended_target, indicator, historical_party_claim, observed_data, causal_assessment, reporting_or_procedure, unspecified; explicit källstatus och oberoende verifikation separat. Utfall på olika nivåer kodas bara om objekt är belagt. D8: N1 lag/rättspraxis, N2 nationell vägledning/utredning, N3 lokal/regional riktlinje, N4 avtalets egen text; external_legal_review = NOT_PERFORMED om ej särskilt verifierad. 

## K01–K15: observerbara jämförelsefält, inga poäng

| Axeln | Observerbart underlag | Avgränsning / okänt |
|---|---|---|
| K01 | Belagd behovsnivå B1–B5, multivärde | UN om nivå inte går att fastställa. |
| K02 | Referent, behovsomfång, målgrupp och geografi | Ingen förmodad bredd från enbart organisationens namn. |
| K03 | Behovets källa, problemformulerare, beslut och deltagande separat | Initiativ ≠ definitionsmandat. |
| K04 | F1–F5 per reglerat objekt + CAP; exempel markeras | Kapacitetskrav ≠ output. |
| K05 | Identifierade arbetsfält och namngivna verksamheter | Ingen automatisk rangordning bred/smal. |
| K06 | Relationen: ömsesidig/uppdragslik/komplementär/integrerad, flervärdig | E3 med alternativ; ingen legal klassifikation. |
| K07 | Eget ansvar, gemensamt arbete, offentlig integration och insyn | Flera samtidiga egenskaper. |
| K08 | Operativa, strategiska, utvecklings-, kunskaps- och andra roller | Flera funktioner per aktör. |
| K09 | Initiativ/agenda/beredning/beslut/insyn/avslut per organ och objekt | Okänd befogenhet UN. |
| K10 | FK-mekanism per förändringsobjekt och godkännande | Princip om flexibilitet är inte mekanism. |
| K11 | Finansieringsobjekt, resurstyp, beloppsstatus | Okänd är inte noll. |
| K12 | Uppföljningsobjekt, nivå, resultatstatus och rapportbörda | Resultatmål ≠ faktisk effekt. |
| K13 | Åtaganden, resurser, rapportering per part (skilda fält) | Ingen total eller symmetrigradering. |
| K14 | Start/slut/tillsvidare, option och avslut | Ingen härledd giltighet från avtalstext. |
| K15 | Explicit självständighet, oberoende röst, driftmandat, insyn och ändringsgränser separat | Egen drift ≠ fri opinionsbildning. |

## Kalibrerings- och godkännandeflöde

1. Frys källa, kodbok och granskningsenhet; bevara E1 i tillåten intern lagring eller exakt käll-locator, inte publikt Git.
2. För enskild kod: identifiera referent, kontrollera inklusion och negativ avgränsning, notera modalitet, aktör, evidensstatus. Tillåt multikodning av olika fenomen men inte dubblering av samma påstående.
3. Vid osäkerhet: behåll alternativ och UN/AM/CO; dokumentera eventuell ny kod som kandidat med motexempel. Inga tysta ändringar.
4. Intern källbaserad kontroll av segmentering, kodval och avgränsningar; dokumentera ändringar och osäkerheter. Ingen extern kodare eller blind överlämning krävs.
5. Ingen frekvensanalys utan denominators, mall-/versionskontroll och urvalskritik. G1 kräver intern källbaserad acceptansrevision och Director-acceptans. G2 kräver full RefA, käll-/rättighets- och integritetsrevision samt publiceringsbeslut. G1-beslutet avser metoden, inte full empirisk verifiering.

2026-12-04: granskningsproceduren reviderad enligt Director. Kod-ID:n och operationella regler oförändrade.

**G1-revision 2026-12-04:** Tidigare pilotkodningar är inte automatiskt godkända sakpåståenden. Använd endast källkontrollerat påstående inom belagd omfattning, bevara osäkerhet, och kontrollera preliminär kodning mot original innan den används i verifierade resultat eller frekvenser. Ingen härledd aktörs- eller normativ attribution enbart från sammansatt föräldraenhet. Se [beslutsunderlag](../pilot/G1-DECISION-RECORD.md). Inga kod-ID:n ändrade.

Director-godkännande 2026-12-04: [G1 PASS](../pilot/G1-APPROVAL.md). G2 HOLD.
