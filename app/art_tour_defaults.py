"""
Starting content for the Art Tour (Tab 7), taken from the marketing team's
"The Vagabond Club Art Tour Instructions" document.

It is copied into the database ONCE, the first time the server starts with the
Art Tour tables empty. After that the database is the source of truth and
staff change everything from the admin — this file is never read again.

Image names that don't start with http are photos bundled with the website
(src/arttour/images/); photos uploaded in the admin are stored as full URLs.
Paragraphs in `body` are separated by a blank line.
"""

DEFAULT_SECTIONS = {'designer': {'label': 'The designer',
              'title': 'Jacques Garcia',
              'body': 'Jacques Garcia, the world-renowned designer who has won many international '
                      'awards, trained in applied arts at the prestigious Penninghen School of '
                      'Interior Design. In the 1980s he began to hone his signature style of '
                      'large-scale elegance, opulence and of richness in design.\n'
                      '\n'
                      'The Vagabond Club was his first project in all of Asia, but he has designed '
                      'other famous hotels around the world, including the Hôtel Costes in Paris, '
                      'Hôtel Majestic in Cannes, La Mamounia in Marrakech and the NoMad in New '
                      'York.\n'
                      '\n'
                      'He designed The Vagabond Club after seeing the 1950 Art Deco heritage '
                      'building the hotel is housed in and walking around the neighbourhoods of '
                      'Little India and Kampong Glam. Himself quite an “Indophile”, he '
                      'incorporates elements of India in his design, from the elephants holding up '
                      'the elevator to the banyan trees in The Whiskey Library and Jazz Club.',
              'image': 'hero-salon-l.webp'},
 'curator': {'label': None,
             'title': 'Art curated by Peter Millard',
             'body': 'Spotted by Satinder Garcha at The EDITION in London, British artist Peter '
                     'Millard was brought to Singapore to curate the art at The Vagabond Club. The '
                     'collection brings together originals, prints, and reproductions from around '
                     'the world, blending diverse artistic styles, heritage, modernity, and '
                     'cultural influences to create a distinctive visual experience.',
             'image': '11-art-curated-by-peter-millard-l.webp'}}

DEFAULT_ARTWORKS = [{'gallery': 'signature',
  'sort_order': 0,
  'title': 'Plaza de Mayo',
  'byline': 'From the series ‘Pop Latino’ (2000)',
  'body': 'Located in front of the elevator, this work is from the series ‘Pop Latino’ (2000).\n'
          '\n'
          'The Argentine artist, born in 1958, started with normal photography, then specialised '
          'in pop art and sub-real photography, known as Latino Pop. He majorly stages portraits '
          'in loud, gaudy colours.',
  'image': '01-plaza-de-mayo-l.webp',
  'thumb': '01-plaza-de-mayo-t.webp'},
 {'gallery': 'signature',
  'sort_order': 1,
  'title': 'The Brass Rhino',
  'byline': 'The Allahbuksh Family',
  'body': 'As you check in at The Vagabond Club, the iconic solid-brass rhino doubles as your '
          'reception desk. Crafted by the Allahbuksh family, whose metalworking skills span '
          'generations of making weapons for Rajasthan’s royal families, it took eight months to '
          'create and weighs more than a living rhinoceros of the same size.',
  'image': '02-the-brass-rhino-l.webp',
  'thumb': '02-the-brass-rhino-t.webp'},
 {'gallery': 'signature',
  'sort_order': 2,
  'title': 'The Banyan Trees',
  'byline': 'The Allahbuksh Family & 100 artisans',
  'body': 'Six golden banyan trees disguise the Salon’s loadbearing pillars, bringing a sense of '
          'opulence to the room.\n'
          '\n'
          'Created by the Allahbuksh family together with 100 artisans from 15 villages in '
          'Rajasthan, each tree features hand-hammered leaves. Look closely to appreciate their '
          'intricate detailing.',
  'image': '03-the-banyan-trees-l.webp',
  'thumb': '03-the-banyan-trees-t.webp'},
 {'gallery': 'signature',
  'sort_order': 3,
  'title': 'Evolution (Megaplex)',
  'byline': 'Marco Brambilla',
  'body': 'Step into the elevator and embark on a cinematic journey that captures The Vagabond '
          'Club’s theatrical spirit. Created in 2010 by Milan-born video artist Marco Brambilla, '
          'Evolution weaves together around 400 film clips, including scenes from Star Wars, '
          'Ben-Hur and Little Shop of Horrors. Set to Prokofiev’s dramatic Dance of the Knights, '
          'the video plays on a continuous loop lasting three minutes and forty seconds.\n'
          '\n'
          'Satinder Garcha and Ms Bedi discovered Brambilla’s work at The Standard in New York and '
          'were inspired to bring that unexpected elevator experience to The Vagabond Club.',
  'image': '04-evolution-megaplex-l.webp',
  'thumb': '04-evolution-megaplex-t.webp'},
 {'gallery': 'signature',
  'sort_order': 4,
  'title': 'The Elephants and the Monkey',
  'byline': 'Franck Le Ray',
  'body': 'From the chair arms to the two grand elephants holding up the elevator, elephants '
          'appear throughout The Vagabond Club. Some command your attention; others reward a '
          'closer look. Designer Jacques Garcia’s love of these creatures is woven into the '
          'smallest details, from golden table legs to the guest room doors.\n'
          '\n'
          'French artist Franck Le Ray, a favourite of Garcia’s, created the two elevator '
          'elephants and the monkey sculpture at the bar. Affectionately named La Mona, Spanish '
          'for “female monkey”, by the bar’s first bartender, a Mexican native, she adds a playful '
          'touch to The Whiskey Library and Jazz Club, inspired by the Parisian salons where art, '
          'literature and lively conversation flourished.',
  'image': '05-the-elephants-and-the-monkey-l.webp',
  'thumb': '05-the-elephants-and-the-monkey-t.webp',
  'extra_image': '05-the-elephants-and-the-monkey-b-l.webp'},
 {'gallery': 'signature',
  'sort_order': 5,
  'title': 'After ‘Three Studies for Portrait of Lucian Freud, 1969’',
  'byline': 'Michel Platnic (2013)',
  'body': 'In the Salon’s bathroom, something unexpected might catch your eye. Michel Platnic’s '
          'After “Three Studies for Portrait of Lucian Freud, 1969” (2013) reinterprets Francis '
          'Bacon’s celebrated triptych depicting fellow artist Lucian Freud.\n'
          '\n'
          'Born in France, Platnic worked as an electrical engineer before becoming an artist at '
          '46. Here, he draws on Bacon’s distinctive style to create an arresting encounter in an '
          'unlikely setting.',
  'image': '06-after-three-studies-for-portrait-of-luci-l.webp',
  'thumb': '06-after-three-studies-for-portrait-of-luci-t.webp'},
 {'gallery': 'signature',
  'sort_order': 6,
  'title': 'Western Christian Civilization',
  'byline': 'León Ferrari',
  'body': 'The most controversial piece at The Vagabond Club is a photograph of León Ferrari’s '
          'provocative sculpture, Western Christian Civilization. Created in protest against the '
          'Vietnam War, it places a figure of the crucified Christ on an American military '
          'aircraft, confronting the relationship between religion, power and violence.\n'
          '\n'
          'An Argentine conceptual artist and human rights activist, Ferrari used unexpected '
          'juxtapositions to challenge political and religious authority.',
  'image': '07-western-christian-civilization-l.webp',
  'thumb': '07-western-christian-civilization-t.webp'},
 {'gallery': 'signature',
  'sort_order': 7,
  'title': 'Art Deco Folding Screen',
  'byline': 'Used in the 1990 film Pretty Woman',
  'body': 'Film lovers might recognise an iconic piece beside the hotel bar: a decorative screen '
          'used in the 1990 film Pretty Woman. Featuring gold-leaf heron and duck motifs against '
          'black lacquer, it reflects the elegance of Art Deco design. Satinder Garcha, Chairman '
          'of The Garcha Group, purchased it at auction, bringing a little Hollywood history to '
          'The Vagabond Club.\n'
          '\n'
          'Can you spot the photograph of Julia Roberts and Richard Gere standing in front of this '
          'very screen?',
  'image': '08-art-deco-folding-screen-l.webp',
  'thumb': '08-art-deco-folding-screen-t.webp'},
 {'gallery': 'signature',
  'sort_order': 8,
  'title': 'Sophia Loren',
  'byline': 'Gifted by Vagabond Guest Klaus Moeller',
  'body': 'An iconic photo of Italian actress Sophia Loren pouring champagne celebrating New '
          'Year’s Eve in Italy, 1963. Located in the lift foyer.',
  'image': '09-sophia-loren-l.webp',
  'thumb': '09-sophia-loren-t.webp'},
 {'gallery': 'signature',
  'sort_order': 9,
  'title': 'Gauri Gill',
  'byline': 'Indian artist',
  'body': 'Photographed by Gauri Gill, an Indian artist specialising in photography manipulation '
          'and editing.',
  'image': '10-gauri-gill-l.webp',
  'thumb': '10-gauri-gill-t.webp'},
 {'gallery': 'curated',
  'sort_order': 0,
  'title': 'Savoir-Faire',
  'byline': 'Henry Clarke (Vogue, December 1957)',
  'body': 'Before fashion filled our feeds, it graced the pages of Vogue. Taken for the magazine’s '
          'December 1957 issue, Savoir-Faire offers a glimpse into that world through the lens of '
          'American fashion photographer Henry Clarke. Its title means “knowing how”, a fitting '
          'expression for the effortless confidence and elegance associated with his work.',
  'image': '12-savoir-faire-l.webp',
  'thumb': '12-savoir-faire-t.webp'},
 {'gallery': 'curated',
  'sort_order': 1,
  'title': 'White Feather (2014)',
  'byline': 'Gregory Prescott',
  'body': 'This black-and-white portrait of Kenyan model Giannina Oteto contrasts a delicate white '
          'feather with her direct gaze. Prescott sees his camera as a paintbrush, using '
          'photography to explore the human form and celebrate beauty across cultures. This '
          'original photograph is displayed in The Salon.',
  'image': '13-white-feather-2014-l.webp',
  'thumb': '13-white-feather-2014-t.webp'},
 {'gallery': 'curated',
  'sort_order': 2,
  'title': 'The Port of Genoa',
  'byline': 'Claude Lorrain',
  'body': 'Painted in oil on canvas around 1627–1629, this view of the Italian port city is among '
          'Claude Lorrain’s early works. A French painter who spent much of his career in Italy, '
          'Lorrain became one of the leading landscape artists of the Baroque period, known for '
          'his carefully composed scenes and atmospheric light.',
  'image': '14-the-port-of-genoa-l.webp',
  'thumb': '14-the-port-of-genoa-t.webp'},
 {'gallery': 'curated',
  'sort_order': 3,
  'title': 'Protima Gauri Bedi',
  'byline': 'N. S. Sareen',
  'body': 'Model, celebrated Odissi dancer and founder of Bombay’s first disco, Protima Gauri Bedi '
          'led an unconventional life spanning fashion, dance and nightlife. Indian photographer '
          'N. S. Sareen captured this image while she was touring with the Rolling Stones. The '
          'original colour photograph is displayed in The Salon.',
  'image': '15-protima-gauri-bedi-l.webp',
  'thumb': '15-protima-gauri-bedi-t.webp'},
 {'gallery': 'curated',
  'sort_order': 4,
  'title': 'Carousel',
  'byline': 'Cara Barer (2007)',
  'body': 'An old book takes on a new form in this 2007 photograph by American artist Cara Barer. '
          'Using a book of landscape photographs, she transforms its pages into a sculptural '
          'composition before capturing it on camera.\n'
          '\n'
          'Inspired by a chance encounter with a Houston Yellow Pages directory, Barer began '
          'soaking, reshaping and dyeing discarded publications, finding new beauty in their '
          'paper, colour and form.',
  'image': '16-carousel-l.webp',
  'thumb': '16-carousel-t.webp'},
 {'gallery': 'curated',
  'sort_order': 5,
  'title': 'Journey to Zaragoza',
  'byline': 'Cara Barer (2009)',
  'body': 'This colour photography shows a map, which was arranged and taken by Cara Barer in '
          '2009.',
  'image': '17-journey-to-zaragoza-l.webp',
  'thumb': '17-journey-to-zaragoza-t.webp'},
 {'gallery': 'curated',
  'sort_order': 6,
  'title': 'Julian Bray',
  'byline': 'British painter',
  'body': 'Architectural forms and mixed media are central to British painter Julian Bray’s work, '
          'which spans personal projects and commissioned pieces. This commissioned painting is '
          'one of four editions.',
  'image': '18-julian-bray-l.webp',
  'thumb': '18-julian-bray-t.webp'},
 {'gallery': 'curated',
  'sort_order': 7,
  'title': 'Cheval Gris Pommelé (1812)',
  'byline': 'Théodore Géricault',
  'body': 'French for “dappled grey horse”, Cheval Gris Pommelé is an oil painting by Théodore '
          'Géricault, a pioneering figure in French Romanticism. A print of this 1812 work is '
          'displayed in The Salon at The Vagabond Club.',
  'image': '19-cheval-gris-pommele-1812-l.webp',
  'thumb': '19-cheval-gris-pommele-1812-t.webp'},
 {'gallery': 'curated',
  'sort_order': 8,
  'title': 'Digital 03, Serie Carum (2013)',
  'byline': 'Carlos Cisneros',
  'body': 'Created through photographic manipulation, this work reflects Carlos Cisneros’s '
          'interest in human behaviour and the social systems that shape it. Based in Tijuana, '
          'Mexico, the artist draws on the popular imagery and folklore of the border region.',
  'image': '20-digital-03-serie-carum-2013-l.webp',
  'thumb': '20-digital-03-serie-carum-2013-t.webp'},
 {'gallery': 'curated',
  'sort_order': 9,
  'title': 'Sebastian Schramm',
  'byline': 'German photographer and graphic designer',
  'body': 'German photographer and graphic designer Sebastian Schramm explores identity and image '
          'through his work. This piece is believed to belong to his Identity and Image series.',
  'image': '21-sebastian-schramm-l.webp',
  'thumb': '21-sebastian-schramm-t.webp'},
 {'gallery': 'curated',
  'sort_order': 10,
  'title': 'Paisaje (Landscape)',
  'byline': 'Esteban Chartrand',
  'body': 'This oil-on-canvas painting depicts the Cuban landscape through the eyes of Esteban '
          'Chartrand, a prominent 19th-century Cuban painter. Influenced by Camille Corot, '
          'Chartrand was known for his detailed landscapes and subdued palette.',
  'image': '22-paisaje-landscape-l.webp',
  'thumb': '22-paisaje-landscape-t.webp'},
 {'gallery': 'curated',
  'sort_order': 11,
  'title': 'Ambrosia Nunc Stans: The Apple',
  'byline': 'Mariska Karto',
  'body': 'Three works from Mariska Karto’s Ambrosia Nunc Stans series are displayed in The Salon. '
          'A Dutch photographic and digital artist with South American, Indonesian and Dutch '
          'roots, Karto combines the human form, nature and textiles in compositions that sit '
          'between reality and dream.\n'
          '\n'
          'Through light and shadow, she creates an intimate, contemplative atmosphere. The title '
          'brings together “food of the gods” and “the standing now”, suggesting a moment '
          'suspended in time.',
  'image': '23-ambrosia-nunc-stans-the-apple-l.webp',
  'thumb': '23-ambrosia-nunc-stans-the-apple-t.webp'},
 {'gallery': 'curated',
  'sort_order': 12,
  'title': 'Ambrosia Nunc Stans: A Daydream',
  'byline': 'Mariska Karto',
  'body': 'Three works from Mariska Karto’s Ambrosia Nunc Stans series are displayed in The Salon. '
          'A Dutch photographic and digital artist with South American, Indonesian and Dutch '
          'roots, Karto combines the human form, nature and textiles in compositions that sit '
          'between reality and dream.\n'
          '\n'
          'Through light and shadow, she creates an intimate, contemplative atmosphere. The title '
          'brings together “food of the gods” and “the standing now”, suggesting a moment '
          'suspended in time.',
  'image': '24-ambrosia-nunc-stans-a-daydream-l.webp',
  'thumb': '24-ambrosia-nunc-stans-a-daydream-t.webp'},
 {'gallery': 'curated',
  'sort_order': 13,
  'title': 'Ambrosia Nunc Stans: Autumn Is Leaving Us',
  'byline': 'Mariska Karto',
  'body': 'Three works from Mariska Karto’s Ambrosia Nunc Stans series are displayed in The Salon. '
          'A Dutch photographic and digital artist with South American, Indonesian and Dutch '
          'roots, Karto combines the human form, nature and textiles in compositions that sit '
          'between reality and dream.\n'
          '\n'
          'Through light and shadow, she creates an intimate, contemplative atmosphere. The title '
          'brings together “food of the gods” and “the standing now”, suggesting a moment '
          'suspended in time.',
  'image': '25-ambrosia-nunc-stans-autumn-is-leaving-us-l.webp',
  'thumb': '25-ambrosia-nunc-stans-autumn-is-leaving-us-t.webp'},
 {'gallery': 'curated',
  'sort_order': 14,
  'title': 'Stroboscopic Image of a Tumbling Sequence',
  'byline': 'Gjon Mili',
  'body': 'A tumbling sequence becomes visible in a single frame in this photograph of the Danish '
          'men’s gymnastics team, first published in LIFE magazine in 1963. Albanian-born '
          'photographer Gjon Mili used stroboscopic lighting to capture successive stages of '
          'movement, revealing the precision behind the athletes’ performance.',
  'image': '26-stroboscopic-image-of-a-tumbling-sequenc-l.webp',
  'thumb': '26-stroboscopic-image-of-a-tumbling-sequenc-t.webp'},
 {'gallery': 'curated',
  'sort_order': 15,
  'title': 'Essäché',
  'byline': 'Flora Borsi (2013)',
  'body': 'Hungarian fine art photographer Flora Borsi uses photographic manipulation to create '
          'surreal images exploring identity, emotion and dreams. Created in 2013, this work '
          'reflects her interest in the relationship between the body and the self, and the '
          'strength and fragility of the human psyche.',
  'image': '27-essache-l.webp',
  'thumb': '27-essache-t.webp'},
 {'gallery': 'curated',
  'sort_order': 16,
  'title': 'Muriel Maxwell',
  'byline': 'Horst P. Horst',
  'body': 'German-born photographer Horst P. Horst (1906–1999) was renowned for his fashion '
          'photography, particularly his work for Vogue. His precise use of light, shadow and '
          'composition gave his images a sculptural quality, combining elegance with a sense of '
          'theatre.',
  'image': '28-muriel-maxwell-l.webp',
  'thumb': '28-muriel-maxwell-t.webp'},
 {'gallery': 'curated',
  'sort_order': 17,
  'title': 'Fashion photography',
  'byline': 'Edward Steichen',
  'body': 'Luxembourg-born American photographer Edward Steichen (1879–1973) helped shape modern '
          'photography. Renowned for his fashion images and portraits, he brought an artistic '
          'approach to commercial photography and became one of the most celebrated photographers '
          'of his era.',
  'image': '29-fashion-photography-l.webp',
  'thumb': '29-fashion-photography-t.webp'},
 {'gallery': 'curated',
  'sort_order': 18,
  'title': 'The Grand Piano',
  'byline': 'Vogue, November 1935',
  'body': 'This photograph was taken in 1935 and published in the November 1935 issue of Vogue. It '
          'shows Margaret Thoran beside a Steinway piano, wearing a satin dress by Jay-Thorpe.',
  'image': '30-the-grand-piano-l.webp',
  'thumb': '30-the-grand-piano-t.webp'},
 {'gallery': 'curated',
  'sort_order': 19,
  'title': 'Collioure Interior (1905)',
  'byline': 'Henri Matisse',
  'body': 'Vibrant colours and bold brushstrokes define this interior scene, painted during '
          'Matisse’s time in Collioure, France. It reflects his pioneering role in Fauvism, which '
          'used expressive colour rather than realistic representation. A painter, printmaker and '
          'sculptor, Matisse helped transform the direction of 20th-century art.',
  'image': '31-collioure-interior-1905-l.webp',
  'thumb': '31-collioure-interior-1905-t.webp'},
 {'gallery': 'curated',
  'sort_order': 20,
  'title': 'Nana Tchitchoua',
  'byline': 'The artist',
  'body': 'Nana Tchitchoua was born in Georgia and immigrated to the US with her family in 1992. '
          'She has dedicated a majority of her artistic career to the pursuit of understanding the '
          'Georgian identity. Majorly, Tchitchoua works in media from painting and collage to '
          'sculpture and film.',
  'image': '32-nana-tchitchoua-l.webp',
  'thumb': '32-nana-tchitchoua-t.webp'},
 {'gallery': 'curated',
  'sort_order': 21,
  'title': 'Found Muses of the Lost Walls',
  'byline': 'Nana Tchitchoua (2010)',
  'body': 'Found Muses of the Lost Walls is part of a series created in 2010.',
  'image': '33-found-muses-of-the-lost-walls-l.webp',
  'thumb': '33-found-muses-of-the-lost-walls-t.webp'},
 {'gallery': 'curated',
  'sort_order': 22,
  'title': 'Nude with Camera',
  'byline': 'Danny Bourne',
  'body': 'Nude with Camera is a work by British photographer and journalist Danny Bourne.',
  'image': '34-nude-with-camera-l.webp',
  'thumb': '34-nude-with-camera-t.webp'},
 {'gallery': 'curated',
  'sort_order': 23,
  'title': 'Three Graces',
  'byline': 'Stephen Ladner',
  'body': 'Based on a photograph taken in 2009, Three Graces reflects American artist Stephen '
          'Ladner’s approach to combining photography and painting. He uses photographs as a '
          'starting point, then paints and edits them to create the finished work.',
  'image': '35-three-graces-l.webp',
  'thumb': '35-three-graces-t.webp'},
 {'gallery': 'curated',
  'sort_order': 24,
  'title': 'Obnoxious Liberals (1982)',
  'byline': 'Jean-Michel Basquiat',
  'body': '',
  'image': '36-obnoxious-liberals-1982-l.webp',
  'thumb': '36-obnoxious-liberals-1982-t.webp'},
 {'gallery': 'curated',
  'sort_order': 25,
  'title': 'Marilyn Monroe and John F. Kennedy',
  'byline': 'Elo Marc (2012)',
  'body': 'Elo Marc is an American artist who uses the technique of photo collages. He utilizes '
          'retro images, illustrations, vectors and colours.\n'
          '\n'
          'In 2012 he made this collage of Marilyn Monroe and John F. Kennedy. It is one of his '
          'most famous pieces.',
  'image': '37-marilyn-monroe-and-john-f-kennedy-l.webp',
  'thumb': '37-marilyn-monroe-and-john-f-kennedy-t.webp'},
 {'gallery': 'curated',
  'sort_order': 26,
  'title': 'CMYK (the creation of retro)',
  'byline': 'Elo Marc',
  'body': 'The artwork is inspired by Elo Marc’s love for vintage textures, particularly those '
          'found on older, weathered objects.',
  'image': '38-cmyk-the-creation-of-retro-l.webp',
  'thumb': '38-cmyk-the-creation-of-retro-t.webp'},
 {'gallery': 'curated',
  'sort_order': 27,
  'title': 'Human Blur 20',
  'byline': 'Sven Pfrommer (2012)',
  'body': 'Sven Pfrommer is a German photographer, lecturer and visual artist, working worldwide.\n'
          '\n'
          'Created in 2012, Human Blur is a series of photographic artworks in which groups of '
          'people are captured in a way that renders them as ethereal silhouettes, often with a '
          'hypnotic and abstract quality.',
  'image': '39-human-blur-20-l.webp',
  'thumb': '39-human-blur-20-t.webp'},
 {'gallery': 'curated',
  'sort_order': 28,
  'title': 'Wiltshire Horn Ram',
  'byline': 'Richard Bailey (2013)',
  'body': 'Richard Bailey was a famous Australian photographer, mostly known for fashion '
          'photography. By taking pictures of animals, he wanted to present individuals, that '
          'often are taken for granted, in a new light. He died in 2010 at the age of 52 from '
          'cancer.\n'
          '\n'
          'This art piece was made in 2013 and shows the profile of a Wiltshire Horn ram.',
  'image': '40-wiltshire-horn-ram-l.webp',
  'thumb': '40-wiltshire-horn-ram-t.webp'},
 {'gallery': 'curated',
  'sort_order': 29,
  'title': 'Jean Shrimpton',
  'byline': 'Vogue, June 1964',
  'body': 'In these images, Jean Shrimpton is photographed for the June 1964 issue of Vogue '
          'magazine, showcasing the elegance and style of the era.',
  'image': '41-jean-shrimpton-l.webp',
  'thumb': '41-jean-shrimpton-t.webp'},
 {'gallery': 'curated',
  'sort_order': 30,
  'title': 'Untitled',
  'byline': 'Philippa Stjernsward',
  'body': 'Philippa Stjernsward is a Kenyan artist, specialising in abstract art, which is derived '
          'from an intuitive process.\n'
          '\n'
          'This piece was done by Stjernsward. It is the 9th part out of a series of 30.',
  'image': '42-untitled-l.webp',
  'thumb': '42-untitled-t.webp'},
 {'gallery': 'curated',
  'sort_order': 31,
  'title': 'Hey You Two',
  'byline': 'Marco Innocenti (2010)',
  'body': 'Marco Innocenti is an Italian artist, primarily known for his collage art works. His '
          'final products are called “RI collage”, which are printed on canvas.\n'
          '\n'
          'This piece is a collage, which shows Russell the Gladiator in company of a girl. It was '
          'made in 2010.',
  'image': '43-hey-you-two-l.webp',
  'thumb': '43-hey-you-two-t.webp'},
 {'gallery': 'curated',
  'sort_order': 32,
  'title': 'Drawing Hands',
  'byline': 'M. C. Escher',
  'body': 'Maurits Cornelis Escher was a Dutch graphic artist, who made mathematically inspired '
          'artworks; majorly woodcuts, lithographs, and mezzotints. He was born in 1898 in '
          'Leeuwarden, Netherlands, and died in 1972 in Laren, Netherlands.\n'
          '\n'
          'A lithograph first printed in January 1948, it depicts a sheet of paper, out of which '
          'two hands rise, in the paradoxical act of drawing one another into existence.',
  'image': '44-drawing-hands-l.webp',
  'thumb': '44-drawing-hands-t.webp'}]
