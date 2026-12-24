+++
title = "Architetti del software. Ma per chi?"
date = 2026-12-24
description = "Se il software diventa facile da produrre, a chi lo vendiamo? Freelance con eserciti di agenti, clienti che fanno da sé e senior che nessuno forma più."

[taxonomies]
tags = ["ia", "coding"]
+++

Scrivere software diventa ogni giorno più semplice. Di solito la notizia viene accolta con entusiasmo: si produce di più, in meno tempo e spendendo meno. Io però continuo a farmi una domanda: se il software diventa facile da produrre, a chi lo vendiamo?

Provo a mettere in fila i pensieri, partendo da quello che vedo già oggi.

## Un prompt e il sito è pronto

Chiedere a un'IA di scriverti un sito web è ormai un gioco da ragazzi. Scrivi un prompt e il sito è lì, pronto da pubblicare.

Ci sarebbe poi da chiedersi chi mai lo guarderà, quel sito, visto che a farla da padroni sono i social e che, quando ti serve qualcosa, lo chiedi direttamente a un'IA. Ma questo forse è un altro problema.

Il punto è che un lavoro che fino a ieri si commissionava e si pagava oggi si può ottenere con una richiesta scritta in una chat. E non credo che la cosa si fermerà ai siti web.

## I freelance con gli "steroidi"

Domani, e forse già nel 2027, molti degli schemi a cui siamo abituati potrebbero non funzionare più.

Prendiamo un modello molto diffuso: la società X vince la commessa e copre la produzione del software grazie a un esercito di freelance alle proprie spalle. Finora ha avuto senso, perché per realizzare un progetto di una certa dimensione servivano molte persone e qualcuno che le coordinasse.

Ora immaginiamo che uno di quei freelance abbia a disposizione un esercito di agenti. Potrebbe offrire lo stesso tipo di servizio da solo, magari a un terzo o a un quarto del costo. A quel punto la società X si ritrova a competere proprio con le persone che fino al giorno prima lavoravano per lei, e per una piccola o media impresa informatica reggere quel confronto sui prezzi può diventare insostenibile.

Certo, gli agenti può usarli anche la società X, e in più può garantire una continuità che una persona sola fatica a offrire. Ma per restare sul mercato dovrà abbassare i prezzi, e di tutti quei freelance non avrà più bisogno nemmeno lei.

Per il cliente cambia tutto. Dove prima sceglieva tra 10 società del settore, domani potrebbe scegliere tra 100 fornitori, e molti non sarebbero nemmeno società: sarebbero singoli freelance con gli "steroidi".

Letta così, sembrerebbe una buona notizia almeno per loro: il mercato diventa più competitivo, i prezzi scendono, ma le società ne soffrono, i freelance da collaboratori alla fine diventano fornitori. Ma è una lettura che si ferma troppo presto.

## Il cliente diventa il fornitore

Parliamoci chiaro. Oggi, se ti serve un sito di rappresentanza, se devi interfacciarti con un determinato servizio, se ti serve fare una cosa qualsiasi, a chi ti rivolgi per primo?

Apri la chat della tua IA e glielo chiedi. O meglio ancora, lo fai fare direttamente a lei.

È questo il passaggio che mi preoccupa di più. Finché aumentano i concorrenti, il mercato diventa più duro, ma resta un mercato: c'è qualcuno che ha bisogno e qualcuno che vende. Se invece è il cliente a produrre da sé quello che gli serve, gran parte di quelle vendite semplicemente non avviene. I 100 fornitori si contendono il poco lavoro che resta.

Il cliente internalizza lo sviluppo e diventa il fornitore di se stesso. Magari assume 2 o 3 persone che seguano la cosa. Forse. Oppure si prende un solo freelance "dopato", magari due, e gli basta così.

So già che cosa mi si può obiettare. Un sito di rappresentanza non è un programma che gestisce paghe o dati sanitari: lì servono manutenzione, sicurezza e qualcuno che risponda degli errori. E se il software costa meno, magari lo chiederà anche chi finora non poteva permetterselo. È vero, il lavoro non sparirà del tutto. Ma se una persona sola può fare quello che prima facevano in dieci, la domanda dovrebbe crescere di dieci volte solo per tornare al punto di partenza.

Per le grandi aziende va fatto un discorso a parte. Avere una società esterna che risponda, per contratto e davanti alla legge, di eventuali disservizi probabilmente vincerà sulla voglia di internalizzare. Le software house quindi non spariranno, ma molte potrebbero ridimensionarsi e trasformarsi in qualcosa di diverso: un guscio che offre garanzia legale, continuità e gestione del rischio, appoggiato a un nucleo piccolissimo di 2 o 3 senior o freelance molto produttivi con i loro agenti IA. Il cliente continua a pagare una società, ma dietro quella società l'esercito non c'è più.

E allora, tutto l'esercito di freelance che c'era prima?

## "Dovete fare gli architetti"

Per loro la risposta è già pronta, e arriva da chi "la vede lunga": non siete più sviluppatori, dovete cambiare approccio, dovete fare gli architetti del software.

Il ragionamento, in sé, fila: se il codice lo scrivono gli agenti, alle persone resta il compito di decidere che cosa costruire, come organizzarlo e come verificare che funzioni e magari, avere così la libertà di creare cose nuove.

Anche se poi ci dicono pure che il codice, ormai, è inutile ricontrollarlo. Su questo non sono d'accordo, e l'ho già scritto in [L'IA nella programmazione: strumento o stampella?](https://blog.marcobollero.it/blog/ai-strumento-o-stampella/): il codice generato va letto, capito e verificato, sempre. Ma per giudicarlo bisogna sapere che cosa cercare.

## Architetti non ci si improvvisa

Per fare l'architetto non basta saper sviluppare. Bisogna conoscere i pattern, sia quelli del codice sia quelli architetturali, e soprattutto bisogna sapere quando applicarli. E questo non lo impari se non ci butti il sangue, se quei pattern non li "vivi".

Qualcuno dirà che ai pattern ci pensa l'IA. Io ne dubito. L'IA cerca di risolvere il problema che ha davanti, non quello che avrai dopo 100 iterazioni.

Facciamo un esempio. Chiedi a un'IA di inviare un'email di conferma a ogni ordine, e lei aggiunge l'invio dentro la funzione che registra l'ordine. Funziona. Poi chiedi anche l'SMS, poi l'avviso al magazzino, poi la notifica al corriere. Ogni volta funziona, e ogni volta quella funzione si allunga. Chi ci è già passato riconoscerebbe, a un certo punto, che il problema non è più aggiungere un'altra notifica, ma separare la registrazione dell'ordine da tutto quello che ne consegue, per esempio introducendo un Observer. L'esperienza serve anche a capire quando è arrivato il momento di cambiare approccio, di rimettere mano a quello che si era fatto all'inizio.

Prompt dopo prompt, difficilmente l'IA si fermerà a riscrivere tutto applicando il pattern giusto, a meno che non sia tu a chiederglielo in modo esplicito. Se non sei tu a definirlo prima, o a riconoscere il momento in cui serve, difficilmente lo farà al posto tuo.

Non sto sostenendo che l'IA sia incapace di progettare una buona architettura: se la guidi bene, può farlo. Sto sostenendo che delegare la produzione del codice non equivale automaticamente ad acquisire le competenze necessarie per governarne lo sviluppo.

## Chi formerà i prossimi?

I pattern forse li puoi studiare sui libri, ma in genere si imparano sul campo, oppure grazie a un senior che ti indirizza fin da subito.

Solo che molti dei senior che conosco a breve andranno in pensione. E chi prenderà il loro posto? Se il codice lo scrivono gli agenti e alle aziende bastano 2 o 3 persone già esperte, o un solo freelance "dopato", per molte aziende potrebbe diventare sempre meno conveniente assumere un junior e dargli il tempo di sbagliare. Eppure è proprio così che si diventa senior.

Ci chiedono quindi di diventare tutti architetti proprio mentre rischia di sparire il percorso che permette di diventarlo.

## Architetti, ma per chi?

C'è poi il problema da cui sono partito. Il consiglio di "fare gli architetti" parla solo di come cambia il nostro lavoro e dà per scontato che dall'altra parte ci sia ancora qualcuno disposto a comprarlo. Ci spiega come produrre software in modo diverso, senza dirci chi ce lo chiederà.

Per quei pochi che hanno già l'esperienza necessaria, probabilmente il lavoro ci sarà ancora. Ma tutti gli altri?

Quindi va bene, facciamo gli architetti. Ma architetti per chi, se ormai il software ognuno se lo fa da sé? E tra dieci anni, quando quel software andrà rimesso in piedi, chi sarà ancora capace di farlo?
