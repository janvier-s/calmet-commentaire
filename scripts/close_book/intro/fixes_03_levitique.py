"""Lévitique. Corrections des trois parties de l’introduction, relues sur les scans."""
import re


def tidy(text):
    text = text.replace("\u00a0", " ").replace(" ,", ",")
    text = re.sub(r"(?<=[^\s;:?!]) ?([;:?!])(?=[\s_^]|$)", r" \1", text)
    return re.sub(r" *\^\{\( *([a-z]) *\)\}", r"^{(\1)}", text)


TITLE = {1: 'PRÉFACE', 2: 'PRÉFACE', 3: 'PRÉFACE', 4: 'PRÉFACE', 5: 'PRÉFACE', 6: 'PRÉFACE'}

F = {1: [('CE Livre', 'Ce Livre'), ('nom de, _Loi', 'nom de _Loi'), ('Chapitre xxix. de', 'Chapitre 29 de')],
 2: [('comment on envoyait le bouc émissaire, et comment', 'comment'),
     ('on employait le bouc', 'on envoyait le bouc'),
     ('qui commettent des mariages', "qui commettent l'adultère, ou qui s'engagent dans des mariages"),
     ('Chapitre XXIII.', 'Chapitre 23.')],
 3: [('Pentecôte ;', 'Pentecôte,'),
     ('A ne considérer', 'À ne considérer'),
     ('ne sont que rappeler', 'ne font que rappeler'),
     ('vous avés', 'vous avez'),
     ('vous brûlés', 'vous brûlez')],
 4: [("blées. Si vous m'offrés", "_Si vous m'offrez"),
     ('vous me faites. Et', 'vous me faites._ Et'),
     ('mangés-en', 'mangez-en'),
     ('plus secrète que', 'plus secrète des sacrifices que'),
     ('usage dés', 'usage dès'),
     ('cet hommage.', 'cette marque de leur dévouement et de leur hommage.'),
     ("ces sacrifices n'aient", 'ces sacrifices')],
 5: [("lorsqu'ils n'en attaquent", "lorsqu'ils invectivent contre les sacrifices, n'en attaquent"),
     ('Si vous eussiés voulu des sacrifices,', '_Si vous eussiez voulu des sacrifices_,'),
     ('je vous en aurais offert ; mais vous ne demandés', '_je vous en aurais offert ; mais vous ne demandez'),
     ('rejetterés', 'rejetterez'),
     ('humilié. Et', 'humilié._ Et'),
     ('Vous ne demandés', '_Vous ne demandez'),
     ("vous m'avés donné des oreilles", "vous m'avez donné des oreilles_"),
     ("Vous n'exigés", "_Vous n'exigez"),
     ("prêt, lorsque vous m'avés", "prêt_, lorsque vous m'avez"),
     ('Je ne prendrai', '_Je ne prendrai'),
     ('maison, ni les bêtes', 'maison, ni les boucs de vos troupeaux ; toutes les bêtes'),
     ('sont à moi.', 'sont à moi._'),
     ('Immolés au Très Haut', '_Immolez au Très-Haut'),
     ('rendés-lui vos vœux.', 'rendez-lui vos vœux._'),
     ('remarque deux sortes', "remarque qu'il y a dans l'ancien Testament deux sortes"),
     ("et d'obligation, et les", "et d'obligation ; et les"),
     ('Ils peuvent ne pas offrir', 'Ils peuvent ne lui pas offrir'),
     ('commandés dans la Loi', 'commandés dans sa Loi'),
     ('vous présentés', 'vous présentez'),
     ('vous lui offrés', 'vous lui offrez'),
     ('Offrés-le', 'Offrez-le'),
     ('cet énigme', 'cette énigme')],
 6: [('proportionées', 'proportionnées'),
     ('Loi ancienne, les sacrifices et ses', 'Loi ancienne, ses sacrifices et ses'),
     ('ce qui était le plus solide', 'ce qui était de plus solide'),
     ('rerum ....', 'rerum…')]}

FN = {1: {'(b)': 'Chapitre 1.', '(c)': 'Chapitre 2.', '(d)': 'Chapitre 3.', '(e)': 'Chapitres 4, 5, 6 et 7.'},
 2: {'( a )': 'Chapitre 8.',
     '( b )': 'Chapitre 9.',
     '( c )': 'Chapitre 10.',
     '( d )': 'Chapitre 11.',
     '( e )': 'Chapitre 12.',
     '( f )': 'Chapitre 13.',
     '( g )': 'Chapitre 14.',
     '( h )': 'Chapitre 15.',
     '( i )': 'Chapitre 16.',
     '( k )': 'Chapitre 17.',
     '( l )': 'Chapitre 18.',
     '( m )': 'Chapitre 19.',
     '( n )': 'Chapitre 20.',
     '( o )': 'Chapitre 22.'},
 3: {'(a)': 'Chapitre 24.',
     '(b)': 'Chapitre 25.',
     '(c)': 'Chapitre 26.',
     '(d)': 'Chapitre 27.',
     '(e)': 'Psaumes 50:19. Sacrificium Deo spiritus contribulatus : cor contritum et humiliatum, Deus, non despicies. '
            'Voyez Jérémie 35:15, Osée 14:2-3, Joël 2:12-13, etc.',
     '(f)': 'Ἡ γὰρ ἀληθὴς ἱερουργία τίς ἂν εἴη, πλὴν ψυχῆς θεοφιλοῦς εὐσέβεια ; Philon, Vie de Moïse, livre 3.',
     '(g)': 'Isaïe 1:11-13.',
     '(h)': 'Amos 5:21-22.'},
 4: {'( a )': 'Jérémie 7:21.',
     '( b )': 'Saint Chrysostome, sur le Psaume 49.',
     '( c )': 'Saint Irénée, livre 4, chapitre 28.',
     '( d )': 'Origène, Homélie 7 sur les Nombres.',
     '( e )': 'Saint Chrysostome, Contre les Juifs.',
     '( f )': 'Saint Cyrille, Contre Julien, livre 4.',
     '( g )': 'Théodoret, Thérapeutique des maladies helléniques.',
     '( h )': 'Saint Jérôme, sur Ézéchiel 20.',
     '( i )': 'Saint Thomas, Somme théologique, 1-2, question 102, article 3.'},
 5: {'(a)': 'Psaumes 50:18.',
     '(b)': 'Psaumes 39:7-8.',
     '(c)': 'Psaumes 49:9.',
     '(d)': 'Dans saint Augustin, Questions sur les deux Testaments, question 103.',
     '(e)': 'Malachie 1:8.',
     '(f)': 'Saint Augustin, Contre Fauste, livre 20, chapitre 18. In victimis pecorum quas offerebant Deo, sicut re tanta '
            'dignum erat, prophetiam celebrabant futuræ victimæ, quam Christus obtulit. Le même, sur le Psaume 39, verset '
            '7.',
     '(g)': 'Saint Irénée, livre 4, chapitre 28.'},
 6: {'(a)': 'Origène, Contre Celse, livre 7.',
     '(b)': 'Ézéchiel 20:25.',
     '(c)': 'Hébreux 7:16.',
     '(d)': 'Romains 7:14. Scimus enim quia lex spiritualis est.',
     '(e)': '2 Corinthiens 3:6. Littera occidit, spiritus autem vivificat.',
     '(f)': 'Hébreux 10:1.'}}


def _spaced_markers():
    """Four transcriptions add spaces inside the note labels only."""
    from lib import load, mod
    pages = {}
    for number in (2, 4, 29, 30):
        if number not in F:
            continue
        page = load(number)
        text = tidy(mod(page["body_text"]))
        for old, new in F.pop(number):
            assert text.count(old) == 1, (number, old)
            text = text.replace(old, new)
        page["body_text"] = text
        page["section_title"] = TITLE[number]
        for note in page["footnotes"]:
            label = note["marker"]
            note["text"] = FN[number][label]
            note["marker"] = label.replace(" ", "")
        pages[number] = page
    return pages


PAGES = _spaced_markers()
