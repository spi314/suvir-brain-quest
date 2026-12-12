#!/usr/bin/env python3
"""Build week-dec14-18.html from week-dec7-11.html: swap title, header, grown-up card,
and the const DAYS/... FACTS data block. Math answers are computed from the same
variables used in the question text (single source), then printed for review."""
import json, random, re

# ---------- helpers ----------
def m(q, ans): return {"q": q, "answer": str(ans), "type": "number", "units": ""}
def mc(q, opts, a): return {"q": q, "opts": opts, "a": a}

DAYS = []

# ===================== MON Dec 14 =====================
p1 = 23; a1 = 4*p1
p2a, p2b = 36, 18; a2 = 3*p2a+p2b
p3d, p3p, p3x = 5, 24, 31; a3 = p3d*p3p+p3x
p4t, p4p = 250, 87; a4 = p4t-p4p
p5 = 6*45
p6b, p6n, p6x = 8, 32, 75; a6 = p6b*p6n+p6x
p7t, p7n, p7v = 400, 5, 38; a7 = p7t-p7n*p7v
p8t, p8n, p8s = 7, 28, 95; a8 = p8t*p8n-p8s
p9a, p9b = 3*47, 4*36; a9 = abs(p9a-p9b); assert p9a != p9b
p10t, p10n, p10v = 1000, 8, 65; a10 = p10t-p10n*p10v
mon_math = [
  m(f"A bar model shows 4 equal bars, and each bar is {p1}. What do all 4 bars show together?", a1),
  m(f"A bar model shows 3 bars of {p2a} and one more bar of {p2b}. What is the total?", a2),
  m(f"Elena reads {p3p} pages a day for {p3d} days, and then {p3x} more pages. How many pages does she read in all?", a3),
  m(f"A long bar of {p4t} is split into two parts. One part is {p4p}. What is the other part?", a4),
  m(f"A model shows 6 equal bars of 45. What is the total?", p5),
  m(f"The school collects {p6b} boxes of {p6n} cans each, plus {p6x} loose cans. How many cans is that in all?", a6),
  m(f"A total bar of {p7t} has two parts. One part is {p7n} × {p7v}. What is the other part?", a7),
  m(f"A baker makes {p8t} trays of {p8n} muffins and sells {p8s} of them. How many muffins are left?", a8),
  m(f"🚀 Bar A is 3 bars of 47. Bar B is 4 bars of 36. How much longer is the longer bar?", a9),
  m(f"🚀 A total of {p10t:,} is split into two parts. One part is {p10n} × {p10v}. What is the other part?".replace(",", ","), a10),
]
DAYS.append({
 "tab":"Mon","date":"Dec 14","title":"A Story Worth Telling",
 "read":"<p>Long before books, Inuit families shared stories out loud. After dark, when winter storms shook the snow house, an elder would begin a tale. Children learned about brave hunters, clever animals, and the rules of the sea ice. These stories were not just fun. They taught lessons that kept people safe.</p><p>Because the stories were spoken, not written, they lived in people's memories. A story that was told well could travel from one generation to the next for hundreds of years. Today, many Inuit communities still honor this tradition by gathering to share stories out loud, just as Suvir's class did with their own tundra tales.</p>",
 "mission":"Write the <b>main idea</b> of the passage in one sentence. Then write a three-sentence <b>summary</b>: one sentence about life before books, one about how stories survived, and one about today. Finally, pick the correct reflexive pronoun: The youngest child repeated the story to (her / herself). The children taught (theirselves / themselves) the words. I said to (me / myself), \"Remember this tale!\" <b>🚀 Stretch:</b> explain why a spoken story might change over a hundred years, in two sentences.",
 "science":"<p><b>Always Science:</b> Winter animals have three main plans: migrate (move away), hibernate (sleep deeply), or adapt (change to live with the cold). Sort these animals into the three plans: goose, black bear, arctic fox, monarch butterfly, frog, caribou. Then pick one adapted animal and write how it survives.</p>",
 "world":{"kind":"Language","title":"Stories that travel by voice","html":"<p>A story told out loud is part of an <b>oral tradition</b>. Inuktitut, the language of many Inuit communities in Canada, was spoken for thousands of years before it was written down. Try this: ask a grown-up to tell you a short family story, then tell it back to them without missing the three most important parts.</p><p><details><summary>Check after trying</summary>A good retelling keeps who, what happened, and how it ended - in the right order.</details></p>"},
 "math":mon_math,
 "quiz":[
   mc("What is the main idea of the passage?",["Winter storms were very strong","Spoken stories taught lessons and carried Inuit traditions through time","Children liked staying up late"],1),
   mc("Where did the stories live before writing?",["In people's memories","In snow houses","In picture books"],0),
   mc("In the passage, \"generation\" means:",["A group of people born around the same time, before or after others","A kind of story","A snow storm"],0),
   mc("Which is the best summary of the passage?",["Inuit families used spoken stories to teach and to carry traditions, and many still share stories out loud today","Elders told stories only during storms","Books were invented by children"],0),
   mc("Which sentence uses a reflexive pronoun correctly?",["The children taught themselves the words.","The children taught theirselves the words.","The elder told the story by ourselves."],0)],
 "watch":{"url":"https://www.youtube.com/watch?v=LbO3lRXT0ww","label":"EasyTeaching: Main Idea | Summarising | Reading Strategies"},
 "reward":{"url":"https://www.youtube.com/watch?v=0N7FGPeykfE","label":"SciShow Kids: Animals with Winter Coats!"}})

# ===================== TUE Dec 15 =====================
t1 = 3*24; t2 = 24+72
t3r, t3b = 5*18, 4*21; t3 = abs(t3r-t3b)
t4 = 136//4; assert 136 % 4 == 0
t5 = 315//5
t6a, t6b = 7*14, 6*16; t6 = abs(t6a-t6b)
t7 = 7*9+5
t8 = 4*17-17
t9 = 96//4*3
t10 = 140//7
tue_math = [
  m("Tom's bar is 24. Kim's bar is 3 times as long as Tom's. How long is Kim's bar?", t1),
  m("Tom's bar is 24 and Kim's bar is 3 times as long. How long are their bars together?", t2),
  m(f"A red bar is 5 × 18 and a blue bar is 4 × 21. How much longer is the longer bar?", t3),
  m("Sam has 136 stickers. That is 4 times as many as Ben has. How many stickers does Ben have?", t4),
  m("In a comparison model, one big bar of 315 is made of 5 equal small bars. How long is each small bar?", t5),
  m("Ana scores 7 rounds of 14 points. Bo scores 6 rounds of 16 points. How many more points does the higher scorer have?", t6),
  m("Luis is 9 years old. His grandfather is 7 times as old as Luis. How old will his grandfather be in 5 years?", t7),
  m("A hardcover book costs 4 times as much as a $17 paperback. How much MORE does the hardcover cost?", t8),
  m("🚀 Two numbers add to 96. One is 3 times the other. (Bar model: 4 equal parts in all.) What is the bigger number?", t9),
  m("🚀 A is twice B, and B is twice C. Together A, B, and C are 140. (Bar model: 4 + 2 + 1 equal parts.) What is C?", t10),
]
DAYS.append({
 "tab":"Tue","date":"Dec 15","title":"The Clever Raven",
 "read":"<p>One dry summer, a raven found a pitcher with a little water at the bottom. His beak could not reach it. He thought about knocking the pitcher over, but then the water would spill into the dust. Instead, he dropped pebble after pebble into the pitcher. Slowly, the water rose, until at last the raven could drink.</p><p>That old fable has been retold for more than two thousand years. Each teller changes it a little. Some give the raven a name. Others add a friend who gives up too soon. But the heart of the story stays the same: a tricky problem can be solved with patience and a clever plan.</p>",
 "mission":"Put these events in order: the water rises; the raven finds the pitcher; the raven drops pebbles; the raven drinks. Then pick the correct objective pronoun: The pitcher was too deep for (he / him). The pebbles helped (they / them). A crow saw the raven and copied (he / him). Finally, write YOUR OWN exciting ending for the story, in two or three sentences, about what the raven did next. <b>🚀 Stretch:</b> rewrite your ending so the very last sentence is a surprise.",
 "science":"<p><b>Always Science:</b> Why can you see your breath on a cold morning? The air in your lungs is warm and wet. When it meets cold outside air, the water vapor cools and turns into tiny droplets, like a mini cloud. Breathe on a cold window or a mirror and watch what happens. Write what you see and why it happens.</p>",
 "world":{"kind":"How things work","title":"What makes an ending exciting?","html":"<p>Writers have a few favorite tricks for endings: a surprise twist, a question that gets answered at the very last moment, a danger that is escaped just in time, or a funny echo of something from the beginning. Think of a book or movie ending you loved. Which trick did it use?</p><p><details><summary>Check after trying</summary>Any of the four tricks counts. The best endings also finish the story's main problem - the raven gets his drink.</details></p>"},
 "math":tue_math,
 "quiz":[
   mc("Why did the raven NOT knock the pitcher over?",["He was not strong enough","The water would spill into the dust","He liked pebbles"],1),
   mc("What is the main idea of the second paragraph?",["Old fables survive because tellers change the details but keep the lesson","Ravens live for two thousand years","Pitchers are made of clay"],0),
   mc("Put the events in order:",["finds pitcher, drops pebbles, water rises, drinks","drops pebbles, finds pitcher, drinks, water rises","water rises, drinks, finds pitcher, drops pebbles"],0),
   mc("Which sentence uses an objective pronoun correctly?",["The pebbles helped them.","The pitcher was too deep for he.","Him found the water."],0),
   mc("In the passage, the \"heart\" of the story means:",["The raven's body","Its most important part - the lesson","The last page"],1)],
 "watch":{"url":"https://www.youtube.com/watch?v=UlxjqEVsBeQ","label":"Practicle Math: Primary 3 Comparison Models (bar models)"},
 "reward":{"url":"https://www.youtube.com/watch?v=TwfKCX_8fbA","label":"SciShow Kids: How do Whales, Penguins, and Polar Bears Keep Warm?"}})

# ===================== WED Dec 16 =====================
w1 = 96//8; w2 = 252//6
w3 = 7*12//4; assert 7*12 % 4 == 0
w4 = 9*16//8
w5 = 459//9
w6 = 156//12
w7 = 5*12//6
w8 = 624//8
w9 = 500//12; assert 500 % 12 != 0
w10 = 960//8//2
wed_math = [
  m("96 ÷ 8 = ?", w1),
  m("252 ÷ 6 = ?", w2),
  m("A bar model shows 7 bars of 12 cookies in all. The cookies are shared equally among 4 teams. How many cookies does each team get?", w3),
  m("A farm packs 9 bags with 16 apples in each bag. All the apples are shared equally among 8 classes. How many apples does each class get?", w4),
  m("A number times 9 is 459. What is the number?", w5),
  m("156 children are put into teams of 12. How many teams is that?", w6),
  m("A bakery bakes 5 dozen rolls (1 dozen = 12). They are shared equally among 6 families. How many rolls does each family get?", w7),
  m("624 ÷ 8 = ?", w8),
  m("🚀 A school packs 500 pencils into boxes of 12. How many FULL boxes does it pack?", w9),
  m("🚀 A bar of 960 is split into 8 equal parts, and then one part is split in half. How long is the half?", w10),
]
DAYS.append({
 "tab":"Wed","date":"Dec 16","title":"The Shortest Day of the Year",
 "read":"<p>Next Monday, December 21, is the winter solstice, the shortest day of the year in the northern half of the world. On that day, the sun follows its lowest path across the sky, and night arrives early. It happens because the Earth leans as it travels around the sun. In December, the northern half tilts away from the sun, so sunlight reaches us at a slant, spread thin and weak.</p><p>Here is the good news hidden inside the darkest day: after the solstice, every day grows a little longer. People have noticed this turn for thousands of years, which is why so many winter holidays celebrate light.</p>",
 "mission":"Write the <b>main idea</b> in one sentence. Then answer in your own words: what causes the short days of December? Finally, summarize the passage in exactly three sentences, one for each of these: what the solstice is, what causes it, and why people have celebrated it. <b>🚀 Stretch:</b> Australia has summer in December. Use the Earth's tilt to explain why.",
 "science":"<p><b>Always Science:</b> On a sunny day this week, measure the shadow of a stick or a fence post at noon. The sun is at its lowest all year right now, so shadows are at their longest. Write down the length, then predict: will the same shadow be longer or shorter at noon in June? Why?</p>",
 "world":{"kind":"Geography","title":"Who has summer in December?","html":"<p>When the northern half of the Earth tilts away from the sun, the southern half tilts toward it. That means December is summer in Australia, Argentina, and South Africa, while it is winter here. Find these places on a map. Which one is closest to the South Pole?</p><p><details><summary>Check after trying</summary>Argentina reaches farthest south - its tip is much closer to the South Pole than Australia's or South Africa's.</details></p>"},
 "math":wed_math,
 "quiz":[
   mc("What is the winter solstice?",["The longest day of the year","The shortest day of the year in the northern half of the world","The coldest day ever recorded"],1),
   mc("What causes short December days?",["The northern half of the Earth tilts away from the sun","Clouds block the sun","The sun moves farther from Earth"],0),
   mc("In the passage, \"slant\" means sunlight arrives:",["Straight down from above","At an angle, spread thin","In rainbow colors"],1),
   mc("What happens to the days right after the solstice?",["They grow a little longer","They stay the same all winter","They grow shorter until spring"],0),
   mc("Which is the best summary?",["The winter solstice is the year's shortest day, caused by Earth's tilt, and after it the days slowly grow longer","December 21 is a holiday in Australia","Shadows are long at noon"],0)],
 "watch":{"url":"https://www.youtube.com/watch?v=anlOhNHlqwg","label":"Khan Academy: Multiplication and division word problems"},
 "reward":{"url":"https://www.youtube.com/watch?v=HQLcYEJLZAA","label":"Twinkl Kids TV: Winter Solstice - Why Days Get Shorter"}})

# ===================== THU Dec 17 =====================
h1 = 3*8+4*3; h2 = 50-6*7
h3 = 100-12*6; h4 = 200-28*4
h5 = 65*4+38; h6 = 145*4-320
h7 = 9*8-25; h8 = 6*14*2
h9 = 2*(14*3+14)
h10 = 7*2**6
thu_math = [
  m("Mia buys 3 notebooks for $8 each and 4 pens for $3 each. How much does she spend in all?", h1),
  m("Leo buys 6 books for $7 each and pays with $50. How much change does he get?", h2),
  m("Nora saves $12 a week for 6 weeks. She wants a $100 scooter. How much MORE does she need?", h3),
  m("Sam reads 28 pages a day for 4 days. His book has 200 pages. How many pages are left?", h4),
  m("A family drives 65 miles a day for 4 days, and then 38 more miles. How many miles is the whole trip?", h5),
  m("A factory fills 145 bottles an hour for 4 hours, and then ships 320 bottles away. How many bottles are left?", h6),
  m("Ava earns $9 for every car she washes. After 8 cars, she spends $25. How much money is left?", h7),
  m("A league has 6 teams with 14 players each. Every player gets 2 wristbands. How many wristbands are needed?", h8),
  m("🚀 A rectangle's length is 3 times its width. The width is 14 cm. What is the perimeter of the rectangle in centimeters?", h9),
  m("🚀 A pattern doubles each time: 7, 14, 28, 56, ... What is the 7th number?", h10),
]
DAYS.append({
 "tab":"Thu","date":"Dec 17","title":"The Story Knife",
 "read":"<p>In some Yup'ik communities of Alaska, children once told stories with a story knife. A storyteller - often a girl or grandmother - would draw pictures in the snow or mud with the knife's ivory blade while telling a tale. Each picture stood for a character or a scene, and the story grew as the drawings grew. When the tale ended, the pictures could be smoothed away, ready for tomorrow's story.</p><p>A story knife turned listening into watching, too. Long before cartoons and movies, children could follow a hero's journey drawn in the snow, scene by scene, by a storyteller who made the pictures move.</p>",
 "mission":"Write the <b>main idea</b> in one sentence. Then pick the correct possessive pronoun: That story knife is (her / hers). The drawings in the snow were (their / theirs). This tale is (our / ours) to tell. Finally, imagine YOU have a story knife. In three sentences, describe the first three pictures you would draw for a story, and give it an exciting last line. <b>🚀 Stretch:</b> explain why drawings might help a listener remember a story better than words alone.",
 "science":"<p><b>Always Science:</b> A hibernating animal slows its whole body down: its heart beats slower, it breathes slower, and its body cools. It lives on the fat it stored in summer and fall. A chipmunk wakes now and then for a snack; a groundhog sleeps the whole winter. Write one way hibernating saves energy, and one animal question you still have.</p>",
 "world":{"kind":"Language","title":"Pictures that tell stories","html":"<p>Story knives are one way people drew their tales. Plains peoples painted stories on buffalo robes and tipis, and many cultures carved or wove pictures that meant whole scenes. Draw three small pictures that tell a simple story - a beginning, a middle, and an end - and see if someone at home can 'read' your story from the pictures alone.</p><p><details><summary>Check after trying</summary>If your reader can say what happened first, next, and last, your picture-story worked.</details></p>"},
 "math":thu_math,
 "quiz":[
   mc("What is the main idea of the passage?",["Story knives let storytellers draw tales in the snow or mud while telling them","Ivory comes from Alaska","Children should not play with knives"],0),
   mc("What happened to the drawings when a tale ended?",["They were framed","They could be smoothed away for the next story","They were painted on walls"],1),
   mc("In the passage, \"scene\" means:",["A smell","One part or moment of a story","A kind of knife"],1),
   mc("Which sentence uses a possessive pronoun correctly?",["That story knife is hers.","The drawings were their.","This tale is ours' to tell."],0),
   mc("How was a story-knife tale like a cartoon?",["Both used moving pictures on a screen","Both showed a story as pictures, scene by scene","Both were made in winter only"],1)],
 "watch":{"url":"https://www.youtube.com/watch?v=e6V5FuDkMG4","label":"EasyTeaching: Reflexive Pronouns"},
 "reward":{"url":"https://www.youtube.com/watch?v=UQjT5uKp2hg","label":"SciShow Kids: Why Are There Seasons?"}})

# ===================== FRI Dec 18 =====================
f1 = 4*25*3; f2 = 11
f3 = 45; f4 = 7*16-40
f5 = 5*68+15
f6 = 8*15//60
f7 = 86//2
sunrise, sunset = 7*60+58, 16*60+35
f8 = sunset - sunrise
f9 = 38*20-38
f10small = (75-13)//2; f10 = f10small*(f10small+13)
fri_math = [
  m("Find 4 × 25 × 3. (Look for an easy pair first!)", f1),
  m("School stops on Dec 24 for winter break and resumes on Jan 4. How many days is it from Dec 24 to Jan 4? (Hint: count the days left in December, then the days in January.)", f2),
  m("A video starts at 1:40 p.m. and ends at 2:25 p.m. How many minutes long is it?", f3),
  m("A bar model shows 7 bars of 16, and then 40 is crossed off. What is left?", f4),
  m("A bar model shows 5 equal bars of 68 plus one small bar of 15. What is the total?", f5),
  m("A video app shows 8 ads, each 15 seconds long. How many whole minutes of ads is that?", f6),
  m("A baker makes 86 cupcakes and gives HALF of them to teachers. How many cupcakes are left?", f7),
  m("On the solstice in Indianapolis, the sun rises at about 7:58 a.m. and sets at about 4:35 p.m. How many minutes of daylight is that?", f8),
  m("🚀 Find 38 × 19 by working out 38 × 20 and adjusting. What is the answer?", f9),
  m("🚀 Two numbers add to 75 and differ by 13. What is their product?", f10),
]
DAYS.append({
 "tab":"Fri","date":"Dec 18","title":"The Week in Review",
 "read":"<p>This week traveled far. On Monday we met stories that live in memory instead of books. On Tuesday a thirsty raven solved his problem one pebble at a time. Wednesday brought the darkest day of the year - and the promise of brighter ones. On Thursday, a small ivory knife drew whole worlds in the snow.</p><p>All of these have something in common. People have always found ways to share what they know: by telling tales, by retelling old fables, by marking the turning sky, and by drawing stories in the snow. Next week is the last short week of school before winter break, and then a brand-new year begins.</p>",
 "mission":"Write a <b>summary</b> of the whole week in three sentences: one about storytelling, one about the solstice, and one connecting idea of your own. Then fix these sentences: 1) The raven solved the problem by hisself. 2) The story knife is her's. 3) Me and him heard the tale. <b>🚀 Stretch:</b> which day of this week would you retell to a friend, and what one sentence would you use to hook them?",
 "science":"<p><b>Always Science:</b> The winter solstice is Monday, Dec 21. Before then, keep a tiny daylight log: write down when it gets dark outside your home two evenings in a row. After the solstice, do it again. Scientists call repeated measurements like these data. What do you predict you will see, and why?</p>",
 "world":{"kind":"Geography","title":"Marking the darkest day","html":"<p>People have watched the solstice for thousands of years. Stonehenge in England lines up with the winter solstice sunset, and many families today mark the longest night with candles, lanterns, or a fire outside. The day is darkest, but it means the sun is coming back. What is one way your family marks a special day each year?</p><p><details><summary>Check after trying</summary>Any yearly tradition counts - birthdays, holidays, first-day-of-school photos. Traditions are how people mark time together.</details></p>"},
 "math":fri_math,
 "quiz":[
   mc("What is the best main idea for this passage?",["People have always found ways to share what they know","Ravens like pebbles","Winter break is long"],0),
   mc("Which day featured the story knife?",["Monday","Thursday","Wednesday"],1),
   mc("In the passage, \"turning sky\" refers to:",["Airplanes","The solstice and the changing length of days","Storm clouds"],1),
   mc("Which sentence is fixed correctly?",["The raven solved the problem by himself.","The story knife is her's.","Me and him heard the tale."],0),
   mc("Which is the best summary of the week?",["A week about how people share knowledge through stories, traditions, and watching the sky","A week about snow","A week about math only"],0)],
 "watch":{"url":"https://www.youtube.com/watch?v=rv025D0ROK8","label":"Khan Academy: Division word problems - how many groups?"},
 "reward":{"url":"https://www.youtube.com/watch?v=IFqQALalXUo","label":"How Do Animals Survive in the Arctic?"}})

# ===================== WEEKLY =====================
WEEKLY = [
  mc("Where did stories live before people wrote them down?",["In libraries","In people's memories","In story knives"],1),
  mc("What does the raven's story teach?",["A tricky problem can be solved with patience and a clever plan","Never drink water","Pebbles are heavy"],0),
  mc("The winter solstice in the northern half of the world is:",["The shortest day of the year","The first day of summer","The longest night in June"],0),
  mc("What causes winter's short days?",["The northern half of the Earth tilts away from the sun","The sun gets colder","The moon blocks the sun"],0),
  mc("What did a storyteller use a story knife for?",["Cutting rope","Drawing pictures of the tale in snow or mud","Carving toys"],1),
  mc("Which sentence uses a reflexive pronoun correctly?",["The children taught themselves the words.","The elder told the story by hisself.","I said to me, remember the tale."],0),
  mc("Which sentence uses a possessive pronoun correctly?",["That story knife is hers.","The drawings were their.","This tale is our's."],0),
  mc("A bar model shows 4 bars of 25 and one bar of 30. What is the total?",["130","120","100"],0),
  mc("Ana has 3 times as many cards as Bo. Bo has 24 cards. How many do they have together?",["72","96","48"],1),
  mc("What happens to the days right after the winter solstice?",["They grow longer","They grow shorter","They stay the same"],0),
]

# ===================== FACTS (30/day) =====================
def gen_facts(seed):
    r = random.Random(seed)
    facts, seen = [], set()
    while len(facts) < 30:
        kind = r.choice(["add","sub","mul","div","mul","div","mulbig"])
        if kind == "add":
            a, b = r.randint(11,89), r.randint(11,89); q, an = f"{a} + {b}", a+b
        elif kind == "sub":
            a = r.randint(30,99); b = r.randint(11, a-5); q, an = f"{a} − {b}", a-b
        elif kind == "mul":
            a, b = r.randint(2,11), r.randint(2,11); q, an = f"{a} × {b}", a*b
        elif kind == "mulbig":
            a, b = r.randint(3,12), r.choice([10,11,12]); q, an = f"{a} × {b}", a*b
        else:
            b = r.randint(2,12); an = r.randint(2,12); a = b*an; q = f"{a} ÷ {b}"
        if q in seen: continue
        seen.add(q); facts.append({"q": q, "a": an})
    return facts

FACTS = [gen_facts(f"dec14-18-d{i}") for i in range(5)]

# sanity: verify every math answer was produced by code (they are, above) and print for review
print("=== MATH REVIEW ===")
for d in DAYS:
    print(f"-- {d['tab']} {d['date']}")
    for i, p in enumerate(d["math"], 1):
        print(f"  {i}. {p['q']}  => {p['answer']}")

blob = "const DAYS=" + json.dumps(DAYS) + ", WEEKLY=" + json.dumps(WEEKLY) + ", FACTS=" + json.dumps(FACTS) + ";"
json.loads(json.dumps(DAYS)); json.loads(json.dumps(WEEKLY)); json.loads(json.dumps(FACTS))
open("/tmp/sbq/newdata.js", "w").write(blob)
print("data block written:", len(blob), "chars")
