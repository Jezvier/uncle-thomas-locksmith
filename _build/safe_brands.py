"""
Safe brand pages: /safe-opening/<brand>/  (added 29 Oct 2026)

Built around how people search (Google SG autocomplete): "<brand> safe forgot
password / battery dead / won't open with correct code / override key / reset
code / manual", and Singapore's "safe box" wording.
Facts from the manufacturers' manuals and support pages in each `sources`. Exception (owner, 6 Nov 2026): Morries,
Uchida, Leeco and Premier have no manuals online; their pages give general advice only, plus retailer facts.
Savco (29 Dec 2026) is the same: company, model and warranty facts are from its own website, the how-to parts are general.
Factory default codes are deliberately NOT published, even where manuals show them.
Independent: not affiliated with any brand.
"""
import brand_extra
import config as C
import re as _re
import unicodedata as _u

DATA = {
"Yale": dict(
 about="Yale safe boxes are among the most common home safes in Singapore, from the YSS standard and value safes to fingerprint models such as the YSS/580/W1 and Yale fire safes.",
 battery="Yale's fingerprint motorised safe takes four AA batteries: replace them when the screen shows Lo-bAT. On the Yale Fire Safe, if the batteries go flat, hold a 9V battery to the two terminals underneath the dial and touch the screen to wake it, then enter your code. Yale says a flat battery doesn't change your PIN.",
 key="Many Yale home safes come with emergency override keys, so keep them outside the safe. The Yale Fire Safe is the exception: Yale says it is not supplied with an override key, which makes the 9V terminals your only way in when the batteries die.",
 code="On Yale motorised safes, open the safe (with the key if needed), hold the Tick key and press 3 together, enter your new code, then repeat the process to confirm it, until the screen shows GOOD. On the Fire Safe, codes of 4 to 12 digits are set with the programming button inside, near the battery compartment.",
 forgot="If you forget the code on a Yale Fire Safe, Yale customer services can send a factory code once you give the serial number, proof of purchase and ID; Yale says it's emailed within 48 hours. For other models, the override key opens the safe so you can set a new code.",
 quirk="A Yale safe that shows an error when you try to set a code usually needs Tick and 3 pressed at the same time: hold Tick first, then press 3.",
 sources=[("Yale Fire Safe FAQ", "https://yalehome.co.uk/support/product-support/safes/fire-safes/faq/"),
          ("Yale motorised safe troubleshooting", "https://yalehome.co.uk/support/product-support/safes/motorized-safes/troubleshooting/"), ("Yale fingerprint motorised safe instructions", "https://yalehome.co.uk/media/wysiwyg/FINGERPRINT_MOTORISED_SAFE_INSTRUCTIONS_UPDATE_22_01_21_V01.pdf"), ("Yale YSS/580/W1 (Yale Singapore)", "https://www.yalehome.com/sg/en/products/digital-safes/elite-safes/yss-580-w1")],
 faqs=[("How do I open a Yale safe with a dead battery?", "Use the override key if your model has one. On the Yale Fire Safe, hold a 9V battery to the terminals under the dial, touch the screen and enter your code."),
       ("I forgot my Yale safe box code. What can I do?", "Open it with the override key and set a new code. For the Fire Safe, Yale can send a factory code with your serial number, receipt and ID. If you can't wait or don't have them, call us."),
       ("Does a Yale fire safe have an override key?", "No. Yale says its Fire Safe isn't supplied with one, so keep spare batteries and a 9V battery handy.")]),

"SentrySafe": dict(
 about="SentrySafe is an American brand whose fire-resistant and security safes are sold by Singapore hardware stores, including electronic models such as the X055, X105 and X125.",
 battery="On the X055/X105/X125, four AA alkaline batteries sit inside the door: take off the cover between the knob and keypad, then slide the battery cover on the back of the door. A red light when you press a key means the batteries are low.",
 key="The override key comes in a bag attached to the owner's manual. SentrySafe warns not to store it inside the safe. To use it, remove the cover between the knob and keypad, insert the key and turn it clockwise, then, while holding it, turn the knob to open.",
 code="With the door open, remove the battery cover and press the key button in the battery compartment. When the yellow light comes on, enter a new code of 2 to 8 digits and press #. If the light flashes with five beeps, the code wasn't saved: start again. Change the factory code as soon as you set the safe up.",
 forgot="Open the safe with the override key, then set a new code. If the key is lost too, SentrySafe's replacement-key service verifies your identity and ownership against the safe's serial number, which takes days.",
 quirk="After a correct code the green light stays on for only 5 seconds: turn the knob within that time, or the safe locks again. Don't force it.",
 sources=[("SentrySafe X055/X105/X125 user manual (Hardware City Singapore)", "https://hardwarecity.com.sg/uploads/product/1637635883_Sentrysafe%20X055%20_%20X105%20_%20X125%20User%20Manual.pdf")],
 faqs=[("How do I open a SentrySafe without the code?", "Use the override key: remove the cover between the knob and keypad, insert the key, turn it clockwise and hold it while turning the knob."),
       ("How many batteries does a SentrySafe take?", "Electronic models like the X055, X105 and X125 take four AA alkaline batteries inside the door."),
       ("I lost my SentrySafe key and code. Can you open it?", "Yes, with proof of ownership. SentrySafe can also supply a replacement key against the serial number and proof of ownership, but that takes time.")]),

"Phoenix": dict(
 about="Phoenix Safe Company is a British safe maker whose electronic security and fire safes are sold internationally. The details differ a lot between models, so the model number on the safe or its paperwork is the first thing to find.",
 battery="Phoenix electronic safes run on batteries inside the door. When the low-battery warning starts, change them straight away, while the keypad still opens the door.",
 key="Many electronic safes hide the emergency key lock under a cover or plug on the keypad. Find yours, and the key, while the safe is open, and keep the key outside the safe.",
 code="Change codes with the door open, following the manual for your model, and change any factory code when you first set the safe up.",
 forgot="Open the safe with the emergency key if you have it, then set a new code following your model's manual.",
 quirk="Always test a new Phoenix code with the door open before closing it.",
 sources=[("Phoenix Safe Company (official site)", "https://www.phoenixsafe.co.uk/")],
 faqs=[("Where is the emergency key slot on a Phoenix safe?", "It depends on the model. Check the manual, or send us a photo of the keypad and door and we'll tell you."),
       ("How do I change the code on a Phoenix safe?", "With the door open, follow the manual for your model, and test the new code before you close the door.")]),

"Honeywell": dict(
 about="Honeywell-branded safes are made under licence by LH Licensed Products and sold widely online, including to Singapore buyers, as digital security and fire safes.",
 battery="Digital Honeywell safes such as the 5100 series take four AA batteries in a compartment on the inside of the door. On those models, pressing LOCK once shows whether the batteries are good or low, and Honeywell says to change all four as soon as they're weak. Fire safes such as the 2605 show a battery meter when you press *.",
 key="Digital models have an override key lock behind a cover: on the 5100 series you lift the cover off with a small screwdriver, and on the 2605 it's a rubber cover. Keep the key outside the safe, never inside it.",
 code="On the 5100 series the pass code is 3 to 6 digits; on fire safes such as the 2605 it's 3 to 8 digits. The 5100 series takes a new user code each time you lock it: enter any 3 to 6 digits and press LOCK. Fire safes such as the 2605 follow their own manual's steps.",
 forgot="On the 5100 series, insert the override key and turn it, press CLEAR, then enter any 3 to 6-digit code and press LOCK. The exact steps depend on whether your key turns right or left, so follow the manual.",
 quirk="Three wrong codes in a row start a lockout: five minutes on the 5100 series, 15 minutes on the 2605. The override key still opens the safe during the lockout.",
 sources=[("Honeywell 5100 series digital security safe manual (honeywellsafes.com)", "https://cdn.shopify.com/s/files/1/0569/0969/3080/files/M5103S-5107S_5103-5108_5112DOJ_5112-5113_5103GS-5107GS_5103G-5108G_5112G-DOJ_5112G-5113G_E_V2_R1_D0.pdf"),
          ("Honeywell 2605 waterproof fire safe manual (honeywellsafes.com)", "https://cdn.shopify.com/s/files/1/0569/0969/3080/files/M2605_2607_2609_E_V3_R0_D4.pdf")],
 faqs=[("Why won't my Honeywell safe keypad respond?", "Usually weak batteries. Open it with the override key, then replace all four AA batteries at once."),
       ("My Honeywell safe locked me out after wrong codes. How long?", "After three wrong codes, five minutes on the 5100 series and 15 minutes on the 2605. The override key still works during the lockout.")]),

"Godrej": dict(
 about="Godrej, from India's Godrej Enterprises Group, makes home and office safes and electronic lockers used across Asia, including by Singapore homes and businesses.",
 battery="Godrej says that if a locker's batteries are weak or dead, you can open it by connecting the external battery adapter (supplied as an accessory with the locker) or with the emergency override keys, then replace the internal batteries once it's open.",
 key="Godrej electronic lockers come with emergency override keys. Keep them somewhere safe outside the locker, along with the external battery adapter.",
 code="Codes are changed from inside the open locker following your model's manual.",
 forgot="Godrej's first step is the master password: open the locker with it. If that's forgotten too, the emergency override keys open it, and you can set a new code.",
 quirk="If you can't find the external battery adapter or the override keys, don't try to force the door. Call us.",
 sources=[("Godrej support: batteries weak or dead", "https://www.godrejenterprises.com/support/locks-and-security/home-security/common-problems/what-can-i-do-if-the-batteries-are-weak-or-dead")],
 faqs=[("How do I open a Godrej safe with dead batteries?", "Connect the external battery adapter that came with the locker, or use the emergency override keys. Then replace the batteries."),
       ("I've lost my Godrej override keys. Can you open the safe?", "Yes. WhatsApp us photos of the safe and proof of ownership, and we'll quote before we come.")]),

"Diplomat": dict(
 about="Diplomat safes come from Diplomat Safe Ltd, a Busan, South Korea maker founded in 1982 that exports to about 70 countries. Its safes carry fire-test certifications from bodies including Sweden's SP, the US UL, Japan's JIS and Russia's GOST. (Burg-Wächter also sells a German safe range called Diplomat: check your safe's label.)",
 battery="Diplomat electronic safes run on batteries. When the keypad dims or stops responding, replace the batteries before assuming the code is wrong, and check your model's manual for its emergency power or key.",
 key="If your Diplomat safe has a backup key or emergency entry, find it now, before you need it, and keep the key outside the safe.",
 code="Codes are changed with the door open, following your model's manual.",
 forgot="Use the backup key if your model has one, then reset the code. If not, call a safe locksmith rather than forcing it.",
 quirk="If the keypad stops accepting codes after a few wrong tries, wait several minutes and enter the code once, slowly, before trying again.",
 sources=[("Busan city: Diplomat Safe Ltd", "https://www.busan.go.kr/eng/bsnews01/798190")],
 faqs=[("Where are Diplomat safes made?", "Diplomat Safe Ltd is based in Busan, South Korea, and was founded in 1982. Burg-Wächter also sells a German range named Diplomat, so check your safe's label."),
       ("My Diplomat safe keypad locked after wrong codes. What now?", "Wait several minutes for it to clear, then enter the code once, slowly. If the code itself is forgotten, call us rather than keep trying.")]),

"Eagle": dict(
 about="Eagle Safes are made by Korea's Sun Safes Mfg., including electronic fire safes such as the YES-M020, which carries Sweden's SP 60-minute paper fire certification.",
 battery="Electronic Eagle safes like the YES-M020 take four 1.5V AA batteries. A dim or silent keypad usually means flat batteries, not a broken lock.",
 key="Check whether your Eagle model has an emergency key, and keep it outside the safe.",
 code="The YES-M020's electronic lock supports two independent passcodes, which suits households where two people need access. Change codes with the door open, following your model's manual.",
 forgot="If you forget the code and your model has no emergency key, a safe locksmith can open it. Don't keep trying codes or force the handle.",
 quirk="On any older dial safe, a dial that turns stiffly or spins freely points to worn lock parts. Stop turning it and call for help.",
 sources=[("Korea JoongAng Daily: Korean safes (Sun Safes / Eagle)", "https://www.koreajoongangdaily.com/business/korean-safes-are-cracking-open-new-market/10061036"),
          ("Eagle YES-M020 specifications (Costco Taiwan, retailer)", "https://www.costco.com.tw/Electronics/Security/Safe/Eagle-Fire-Resistant-Safe/p/117087")],
 faqs=[("Who makes Eagle safes?", "Eagle Safes are made by Sun Safes Mfg. in South Korea."),
       ("What batteries does an Eagle safe use?", "Electronic models such as the YES-M020 take four AA batteries.")]),

"Bumil": dict(
 about="Bumil (Bumilsafe Mfg.) is a South Korean safe maker whose fire safes hold UL (US), P-mark (Sweden), KS (Korea) and JIS (Japan) fire certifications. Bumil lists Singapore among the countries it ships to, and the local company <a href=\"~/safe-opening/savco/\">Savco</a> names Bumil as part of its main business.",
 battery="Bumil electronic safes run on batteries. If the keypad goes dark, try fresh batteries first, following the manual for where they go on your model.",
 key="Check whether your Bumil model has an emergency key, and keep it outside the safe.",
 code="Codes are changed with the door open, following your model's manual.",
 forgot="If the code is forgotten and there's no emergency key, a safe locksmith can open the safe. When a Bumil keypad lock has failed, the lock can often be replaced so you keep the safe.",
 quirk="When an older Bumil keypad stops working even with new batteries, the keypad lock itself may have failed. We've opened Bumil safes like this and fitted a new electronic keypad lock, so the owner kept the same safe.",
 sources=[("Korea JoongAng Daily: Korean safes (Bumilsafe Mfg.)", "https://www.koreajoongangdaily.com/business/korean-safes-are-cracking-open-new-market/10061036"), ("Bumil: certifications and manual downloads (official)", "https://www.bumilsafe.com/article/%EC%84%A4%EB%AA%85%EC%84%9C-%EB%8B%A4%EC%9A%B4%EB%A1%9C%EB%93%9C/7/95/")],
 faqs=[("My Bumil safe keypad is dead even with new batteries. Do I need a new safe?", "Usually not. The keypad lock can often be replaced after the safe is opened. See our photos on the safe combination change page."),
       ("Can you open a Bumil safe without the code?", "Yes, with proof of ownership. Send photos of the safe and we'll quote before we come.")]),

"Savco": dict(
 about="Savco International is a Singapore safe company that began in 1989 as IMA Marketing Agencies. Its website lists home, office, personal and hotel safes, night deposit safes and fireproof filing cabinets, and describes its main business as Bumil, Savco and custom-made safes. So a safe sold by Savco may carry the Bumil name: if yours does, see our <a href=\"~/safe-opening/bumil/\">Bumil safe guide</a>.",
 battery="If a Savco digital safe shows no lights, or beeps without opening, change the batteries first. Look on the outside of the door for a battery cover or a pair of power contacts. If the batteries are on the inside, you need the emergency key or a safe locksmith to reach them.",
 key="On many digital safes the emergency keyhole hides behind a small plastic cover on the front panel, so check there. Savco's website doesn't say which models have one. Its home range also includes safes that use a key and a combination together (listed as SD-102V, SD-102 TD, SD-104 and SD-680), and on those the key alone may not be enough.",
 code="We couldn't find any Savco manuals online, so go by the paper manual, or the instruction sticker if your safe has one. Digital models, such as the S-250 in Savco's personal range, normally take a new code with the door open: test it before you shut the door. On a key-and-combination model, leave a combination change to a safe locksmith.",
 forgot="Bought it recently? Check the warranty before anyone works on the safe. Savco's terms give 12 months from purchase, in Singapore only, ask for the receipt and serial number, and exclude unauthorised repairs. If it's older than that, or you can't wait, a safe locksmith can open it once ownership is confirmed.",
 quirk="When a Savco safe accepts the code but the knob won't turn, suspect weak batteries, or something inside pushing against the door. Fit a fresh set, press the door in with your palm, and turn the knob gently.",
 checked="December 2026",
 sources=[("Savco International: company profile", "http://www.iworldsvcs.biz/savco/about_us.html"), ("Savco: home safe models", "http://www.iworldsvcs.biz/savco/product_safes.html"), ("Savco: personal safe models", "http://www.iworldsvcs.biz/savco/product_personal_safes.html"), ("Savco: warranty terms", "http://www.iworldsvcs.biz/savco/warranty.html")],
 faqs=[("My Savco safe cannot open and the battery is dead. What should I do?", "Look for a battery cover or power contacts on the outside of the door, then for a keyhole behind a small cover on the front. If you find neither, or the key is lost, send us photos of the front of the safe and we'll tell you how we'd open it and the price."),
       ("Can I get a replacement key for a Savco safe?", "Ask Savco or the shop that sold it, with your receipt and the safe's serial number. If they can't help, we can open the safe and tell you whether the lock is worth replacing."),
       ("Are Savco and Bumil safes the same?", "Not exactly. Bumil is a South Korean maker, and Savco is a Singapore company that sells Bumil safes as well as its own Savco range. Check the badge and the label on your safe.")]),

"Booil": dict(
 about="Booil Safes Co. is a South Korean safe maker founded in Busan in 1971 and now based in Gimhae, making fire-resistant and high-security safes for homes and offices.",
 battery="Booil electronic safes run on batteries. A weak or silent keypad usually means the batteries need replacing.",
 key="Check whether your Booil model has an emergency key, and store it outside the safe.",
 code="Codes are changed with the door open, following your model's manual.",
 forgot="Without the code or an emergency key, call a safe locksmith. Don't try to pry the door: fire safes are built to resist it.",
 quirk="Fire safes are heavy and awkward to move. Open them where they stand rather than trying to shift them.",
 sources=[("Booil Safes: company (official)", "https://www.booilsafe.com/sub1_1.php"), ("Booil Safes: history (official)", "https://www.booilsafe.com/sub1_3.php")],
 faqs=[("Where are Booil safes made?", "Booil Safes Co. is based in Gimhae, South Korea. It was founded in Busan in 1971."),
       ("Can you open a Booil fire safe?", "Yes. We open safes where they stand, after checking ownership or business authorisation.")]),

"Chubb": dict(
 about="Chubbsafes traces back to the Chubb brothers' lock workshop founded in 1818 in England. Since 2000 the Chubbsafes brand has been owned under licence by Sweden's Gunnebo Group. Older Chubb safes still turn up in Singapore offices and shophouses.",
 battery="Electronic safe locks run on batteries; mechanical dial and key locks need none. Check which yours has before buying batteries.",
 key="If your Chubb safe has a key lock and the key is lost, the lock usually has to be opened by a safe locksmith and a new lock fitted.",
 code="Changing the combination on a mechanical dial lock needs a change key and care, because a mistake can lock you out. It's a safe locksmith's job.",
 forgot="Forgotten combinations on old Chubb dial safes are a classic safe locksmith job. Don't keep spinning the dial or force the handle.",
 quirk="Chubbsafes are graded for burglary resistance (grades I to VI for safes) by the European Certification Body, and certified for 30, 60 or 120 minutes of fire protection for paper or data.",
 sources=[("Chubbsafes (Wikipedia)", "https://en.wikipedia.org/wiki/Chubbsafes"), ("Chubbsafes (official)", "https://www.chubbsafes.com/")],
 faqs=[("Can you open an old Chubb safe without the combination?", "Yes. Old Chubb dial safes are a safe locksmith's job. We check ownership first, then open it and can fit a new lock."),
       ("Who owns Chubb safes now?", "Since 2000, the Chubbsafes brand has been owned under licence by Gunnebo Group.")]),

"Burg-Wächter": dict(
 about="Burg-Wächter is a German security company whose safes include the Point Safe, Basic Safe, Smart Safe, Home Safe, Karat, Diplomat and Ranger ranges.",
 battery="On most Burg-Wächter electronic safes, the code is kept when you change the batteries; on the Basic Safe, Smart Safe and Uni-Safe it has to be reprogrammed after a battery change. If the keypad does nothing, Burg-Wächter suggests fresh batteries and clean contacts first.",
 key="Some ranges have emergency keys (Basic Safe, Smart Safe and Uni-Safe keep them in a bag in front of the door; the Point Safe in the protective cardboard). But Burg-Wächter says the Home Safe, Combi Line, Karat and Ranger (gun cabinet) ranges generally don't have a mechanical emergency lock.",
 code="On Basic, Smart and Uni-Safe models, codes are reprogrammed with the door open using the inside button. Follow the manual for your range.",
 forgot="With an emergency key, open the safe and reprogram the code. On ranges without an emergency lock (Home Safe, Combi Line, Karat, Ranger), Burg-Wächter asks owners to contact their local dealer. That's where a safe locksmith comes in.",
 quirk="Because several Burg-Wächter ranges have no emergency key, a forgotten code on those safes can't be solved with a key at all.",
 sources=[("Burg-Wächter safe FAQs", "https://burg.biz/en/pages/faqs-safes")],
 faqs=[("Does my Burg-Wächter safe have an emergency key?", "Basic Safe, Smart Safe, Uni-Safe and Point Safe models do. Burg-Wächter says Home Safe, Combi Line, Karat and Ranger models generally don't have a mechanical emergency lock. For other ranges, check your manual."),
       ("Do I lose my code when I change Burg-Wächter safe batteries?", "On most ranges the code is kept. On Basic Safe, Smart Safe and Uni-Safe models it must be reprogrammed.")]),

# ---- Added 6 Nov 2026 at the owner's request, WITHOUT official manuals (none are published online).
# Only general, honest advice plus facts from retailer listings; no model-specific steps or codes.
"Morries": dict(
 about="Morries is a brand sold in Singapore whose electronic digital safes (such as the MS-23DW) have been sold through retailers like <a href=\"https://www.courts.com.sg/morries-electronic-digital-safe-ms-23dw-IP215008.html\" target=\"_blank\" rel=\"noopener\">Courts</a>. Courts lists the MS-23DW with two emergency override keys and AA batteries. Morries doesn't publish its safe manuals online, so if you've lost the paper manual, the steps below are the general ones that apply to most digital safe boxes of this kind.",
 battery="Most digital safe boxes like the Morries models run on AA batteries in a compartment on the inside of the door, which you can't reach while the safe is locked. That's why the emergency key matters: it's the usual way in when the batteries have died.",
 key="The emergency key is the usual way in when the battery is flat or the code is forgotten, which is why so many people search \"Morries safe box cannot open without key\". It usually sits behind a small cover near the keypad. If the key is lost, or it turns but the door still won't open, don't force the handle or the keyhole.",
 code="On most safe boxes of this type, the code is changed from inside the open door, using a small reset button and then entering a new code on the keypad. Because Morries hasn't published its manual online, check the paper manual that came with the safe, or test a new code with the door open before you close it.",
 forgot="If you've forgotten the code, the emergency key is your first option. With no key and no code, the safe needs a safe locksmith: we open it after checking that it's yours, and where the lock still works we keep the safe usable.",
 quirk="A digital safe box that beeps but won't open with the right code usually has weak batteries, or the bolt is pressed against the door frame. Try pressing the door firmly shut while you turn the knob.",
 sources=[],
 faqs=[("My Morries safe box cannot open without the key. What now?", "If the batteries are flat or the code is forgotten, the emergency key is the normal way in. If the key is lost, call us: we open the safe after checking ownership."),
       ("Where's the battery on a Morries safe?", "On most digital safe boxes of this type, the batteries sit inside the door, so you need the key or a working code to reach them."),
       ("Can I get a replacement Morries safe key?", "Morries doesn't publish a key replacement service online. Try the retailer you bought it from, or ask us to open the safe and advise on the lock.")]),

"Uchida": dict(
 about="Uchida fire-resistant safes, with digital or dial locks, are listed by retailers in the region: for example the UBO-140E digital fire-resistant safe, listed by <a href=\"https://mall.lapasar.com/products/156448\" target=\"_blank\" rel=\"noopener\">Lapasar</a>. Many are heavy (the UBO-140E is listed at 140 kg) and are used in homes, shops and offices.",
 battery="On Uchida digital safes, as on most heavy fire-resistant safes with keypads, a dead battery leaves the keypad dark or makes it beep without the bolt moving. Change the batteries if you can reach them. If they're inside the locked door, use the key.",
 key="Many Uchida models combine a keypad or dial with a key, and models differ in what the key does: the UBO-140E listing describes a magnetic touch key for overriding a forgotten password, while on some dual-lock safes the key only works together with the code. That's why \"Uchida safe box how to open\" is such a common search. Check which lock your model has before calling.",
 code="Uchida doesn't publish its manuals online. On most digital fire-resistant safes, the code is changed with the door open, using a reset or programming button inside the door. On dial models, changing the combination is a job for a safe locksmith, because a mistake can lock you out for good.",
 forgot="For an Uchida digital safe with a forgotten code, try the key first if your model has a key-only override. For dial models, or safes where the key doesn't override the code, a safe locksmith is the way in. Many dial locks can be opened without drilling.",
 quirk="Like most heavy fire-resistant safes, an older Uchida can have a door that sits tight in its frame, so the bolt binds. Push the door in firmly before turning the handle.",
 sources=[],
 faqs=[("How do I open an Uchida safe box?", "Use your code, or the override key if your model has one. If the code is forgotten or the dial won't open, call us: we open Uchida digital and dial safes after checking ownership."),
       ("I forgot my Uchida safe box password. What can I do?", "Try the key if your model has a key override. If the key doesn't override the code on your model, or it's a dial safe, a safe locksmith can open it, often without drilling."),
       ("Can you change the combination on an Uchida dial safe?", "Yes. Uncle Thomas changes combinations on mechanical dial safes and tests the new one with you before he leaves.")]),

"Leeco": dict(
 about="Leeco fire-resistant safes and steel office furniture are sold in Thailand, for example by the LEECO shop on <a href=\"https://www.homepro.co.th/p/888175000117\" target=\"_blank\" rel=\"noopener\">HomePro in Thailand</a>, including fire-resistant safes like the ES-7. If yours was bought overseas or second-hand, the paper manual may be long gone.",
 battery="On Leeco safes with an electronic keypad, flat batteries are the most common reason the safe won't respond. If the battery box is on the outside or reachable, replace them with fresh alkaline batteries first. If the keypad stays dark, use the key.",
 key="Many Leeco fire-resistant safes have a key lock as well as a keypad or dial. Find out whether yours needs the key alone or the key and the code together. Keep the key outside the safe and away from the paperwork inside it.",
 code="People search \"Leeco safe box forgot password\" because the manuals are hard to find in English, and Leeco doesn't publish them online. On most keypad models, the code is reset from inside the open door. Dial models differ: the ES-7's listing says its factory-set dial combination can't be changed.",
 forgot="If you've forgotten the code on a Leeco safe and the key alone won't open it, a safe locksmith can. We open it after checking ownership, and where possible we keep the safe usable and set a new code with you.",
 quirk="Leeco's office safes and steel cabinets are often moved between premises. A safe that won't open after a move may have a door that's dropped slightly on its hinges, pressing the bolts against the frame.",
 sources=[],
 faqs=[("I forgot my Leeco safe box password. Can you open it?", "Yes. We open Leeco safes after checking ownership, and set a new code with you where the lock still works."),
       ("Where can I find a Leeco safe manual?", "Leeco doesn't publish its manuals online. If you've lost the paper one, WhatsApp us a photo of the safe's front and lock and we'll tell you what we see."),
       ("Is a Leeco safe fireproof?", "Leeco sells fire-resistant safes. Check your model's label or receipt for its fire rating, and don't assume it protects hard drives unless it's rated for data.")]),

"Premier": dict(
 about="Premier is a name found on budget electronic safe boxes. There's no official online manual or support page for them, which is why \"premier safe box reset password\" is such a common search.",
 battery="Like most small electronic safe boxes, a Premier safe box runs on batteries. If the keypad is dim, slow to respond or beeps without opening, weak batteries are the first suspect. Where the battery cover is on the inside of the door, you'll need the emergency key to reach them.",
 key="Small safe boxes usually come with two emergency keys, often behind a cover beside the keypad. Store one away from the safe, ideally at a different address. Never keep the spare key inside the safe it opens.",
 code="To reset the password on a small electronic safe box, the usual method is: open the door, press the small reset button on the inside of the door, enter a new code and confirm it. Then test it twice with the door open before closing it.",
 forgot="Forgot the code and lost the keys? A safe locksmith can open a Premier safe box, usually with little or no damage, after checking that it's yours. In a rented room or office, we may need the landlord or manager to confirm.",
 quirk="If a Premier safe box opens only sometimes, the battery contacts may be loose or corroded. Clean them, use fresh alkaline batteries, and don't mix old and new.",
 sources=[],
 faqs=[("How do I reset the password on a Premier safe box?", "On most small safe boxes like this, you open the door, press the reset button on the inside of the door, then enter a new code and confirm it. Test it with the door open before closing. If the safe is locked and the code is forgotten, use the emergency key or call us."),
       ("My Premier safe box beeps but won't open. Why?", "Usually weak batteries or a bolt pressed against the frame. Try the emergency key, or push the door shut firmly while turning the knob."),
       ("Can you open a Premier safe box without damaging it?", "Often, yes. We check ownership first and agree the price before we start.")]),
}

SCENARIO = {
"Yale": "A family moves flat and packs their Yale safe box with the batteries still in. Weeks later the keypad is dead, the override key is somewhere in an unopened carton, and the passports they need for a trip are inside. We open the safe and they set a new code.",
"SentrySafe": "Someone stores the SentrySafe override key inside the safe \"for safekeeping\". Months later the batteries die. With the key locked in, there's no way in without a safe locksmith.",
"Phoenix": "An office's Phoenix safe has been opened by the same manager for years. After they leave, nobody knows the master code, and the emergency key went with them. We confirm the company's authorisation, open the safe, and the new manager sets a fresh code.",
"Honeywell": "A home owner tries several old codes on a Honeywell safe and triggers the five-minute lockout, again and again. When none of the codes are right, we open it for them.",
"Godrej": "A family's Godrej locker goes dead. The external battery adapter that came with it was thrown out with the packaging years ago, and the override keys can't be found. We open the locker and they replace the batteries.",
"Diplomat": "Someone enters the wrong code three times on a Diplomat safe and the keypad locks. They keep trying, and it keeps locking. Once it's clear the code itself is forgotten, we open it.",
"Eagle": "An older Eagle dial safe in a shophouse office has a dial that's started to spin freely. The owner keeps turning it, hoping it will catch. We stop that, open the safe and talk through the options.",
"Bumil": "A Bumil home safe's keypad stops working, even with brand-new batteries. The keypad lock has failed, so we open the safe and fit a new electronic keypad lock, and the owner keeps the same safe.",
"Savco": "A family clearing a parent's flat finds a Savco safe with a key and a dial. The key is in a drawer, but nobody knows the numbers. Once they show they're entitled to open it, we open the safe and set a new combination with them.",
"Booil": "An office moving premises finds its Booil fire safe locked, and nobody knows the code. We open it on site before the movers arrive.",
"Chubb": "A business takes over a shophouse and finds an old Chubb safe with a dial and a key lock. No combination, no key. With proof the business owns the premises and contents, we open it and fit a new lock.",
"Burg-Wächter": "An owner forgets the code on a Burg-Wächter Home Safe, then learns that model has no emergency key. We open the safe and talk through options for the lock.",
"Morries": "A Morries digital safe box in a bedroom wardrobe won't respond, and the emergency key went missing during a move. We confirm ownership, open the safe, and advise whether to keep the lock or replace the safe.",
"Uchida": "A shop's Uchida fire-resistant safe has a dial and a key lock. The key is there, but the combination left with a former manager. We open the safe and change the combination with the new owner present.",
"Leeco": "An office's Leeco fire-resistant safe, bought years ago, won't open after the office moves, and nobody has the manual. We open it on site and check the door and bolts.",
"Premier": "A tenant forgets the code on a small Premier safe box in a rented room, and the spare keys are with a former housemate. With the landlord's confirmation, we open the safe and the tenant sets a new code.",
}

SAFE_BRAND_PAGES = list(DATA.keys())


def _slug(n):
    return _re.sub(r'[^a-z0-9]+', '-', _u.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()).strip('-')


BRANDS = [dict(name=b, slug=_slug(b), **DATA[b]) for b in SAFE_BRAND_PAGES]


def _fit(*options, limit=60):
    for o in options:
        if len(o) <= limit:
            return o
    return options[-1][:limit]


def _strip(s):
    return _re.sub(r"<[^>]+>", "", s)


def pills_html():
    return '<ul class="link-pills">' + "".join(f'<li><a href="~/safe-opening/{b["slug"]}/">{b["name"]}{"" if b["name"].lower().endswith("safe") else " safe"}</a></li>' for b in BRANDS) + '</ul>'


# 17 Nov 2026: Yale safe searches are "battery dead (no key)" and "how to get into a Yale safe
# when the battery is dead" (Search Console), so the title leads with that.
# 12 Dec 2026: "bumil safe singapore" is the most common safe search we show for in Singapore.
TITLE_OVERRIDE = {"Yale": "Yale Safe Battery Dead or Won't Open? How to Get In",
                  "Bumil": "Bumil Safe Singapore: Forgot Password or Won't Open?",
                  # 29 Dec 2026: "savco safe cannot open" had 29 Singapore impressions in 30 days with no page of its own.
                  "Savco": "Savco Safe Cannot Open? Battery Dead, Lost Key or Code",
                  # 30 Dec 2026: the words people type for these three (Search Console, Singapore, Nov-Dec).
                  "Morries": "Morries Safe Box Cannot Open? Lost Key or Dead Battery",
                  "Diplomat": "Diplomat Safe Locked Out? How to Open It or Reset the Code",
                  "Eagle": "Eagle Safe: How to Open It When Locked or Code Forgotten"}
H1_OVERRIDE = {"Morries": "Morries Safe Box Cannot Open? What to Try First",
               "Diplomat": "Diplomat Safe Locked Out? How to Open It",
               "Eagle": "Eagle Safe: How to Open It When It's Locked",
               "Savco": "Savco Safe Cannot Open? What to Try First"}
# Replaces the automatic "short answer" where the search asks something more specific.
SHORT_OVERRIDE = {
    "Diplomat": "If a Diplomat safe has locked you out after wrong codes, stop pressing keys and wait several minutes, then enter the code once, slowly. If it's still locked, change the batteries if you can reach them, and use the backup key if your model has one. Don't force the handle.",
    "Eagle": "If the keypad is dim or silent, change the batteries first: electronic models such as the YES-M020 take four AA. If the code is forgotten, use the emergency key if your model has one. If it's a dial safe and the dial is stiff or spins freely, stop turning it and call for help."}
DESC_OVERRIDE = {"Yale": "Yale safe battery dead, no override key, or won't open with the correct code? How a 9V battery can wake some models, what to try next, and 24/7 safe opening.",
                 "Savco": "Savco safe cannot open? What to try when the battery is dead, the key is lost or the code is forgotten, and 24/7 safe opening in Singapore from S$120.",
                 "Morries": "Morries safe box cannot open? What to try when the battery is dead, the key is lost or the password is forgotten, plus 24/7 safe opening in Singapore.",
                 "Diplomat": "Diplomat safe locked out after wrong codes? How long to wait, how to open it with the backup key, resetting the code, and 24/7 safe opening in Singapore.",
                 "Eagle": "How to open an Eagle safe when the battery is dead, the code is forgotten or the dial is stuck: what to try first, plus 24/7 safe opening in Singapore."}


def build(x):
    C_ = x["C"]
    for b in BRANDS:
        n = b["name"]
        path = f"safe-opening/{b['slug']}/"
        # Titles matched to real Search Console queries where a brand has enough data.
        title = TITLE_OVERRIDE.get(n) or _fit(f"{n} Safe Forgot Password, Battery Dead or Won't Open?",
                     f"{n} Safe: Forgot Code, Battery Dead, Won't Open",
                     f"{n} Safe Forgot Code or Won't Open?")
        h1 = H1_OVERRIDE.get(n) or f"{n} Safe Forgot Password, Battery Dead or Won't Open?"
        short = SHORT_OVERRIDE.get(n) or f"""{_strip(b["battery"]).split(". ")[0].rstrip(".")}. {_strip(b["key"]).split(". ")[0].rstrip(".")}. Don't force the handle."""
        desc = _fit(f"{n} safe box forgot password, battery dead or won't open with the correct code? Override key, batteries and code reset explained, plus 24/7 safe opening in Singapore.",
                    f"{n} safe box forgot password, battery dead or won't open? Override key, batteries and code reset explained, plus 24/7 safe opening in Singapore.",
                    f"{n} safe won't open? Batteries, override key and code reset explained, plus 24/7 safe opening in Singapore.", limit=160)
        desc = DESC_OVERRIDE.get(n, desc)
        crumbs = [("Home", ""), ("Services", "services/"), ("Safe opening", "safe-opening/"), (n, path)]
        # Brand-specific FAQs only (17 Nov 2026): the "can a locksmith open it" and price answers were the
        # same on all 15 pages. Price and training are one line in "When to call" below.
        faqs = b["faqs"]
        jobs = getattr(C_, "BRAND_JOBS", {}).get(f"safe:{n}", [])   # real jobs only (config.JOBS)
        recent = "".join(f'<div class="callout"><p><strong>Recent job:</strong> {j}</p></div>' for j in jobs)
        pic = x["photo"](path) if path in C_.PHOTOS else ""
        i = [o["slug"] for o in BRANDS].index(b["slug"])
        near = (BRANDS[i + 1:] + BRANDS[:i])[:5]
        others = " · ".join(f'<a href="~/safe-opening/{o["slug"]}/">{o["name"]}</a>' for o in near)
        src = ""
        b = dict(b, sources=b["sources"] + brand_extra.sources("safe", n))
        if b["sources"]:
            src = ('<p class="note"><strong>Sources:</strong> ' +
                   " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in b["sources"]) +
                   f". Checked {b.get('checked', 'October 2026')}. We never publish factory default codes.</p>")
        body = (x["page_hero"](crumbs, h1,
                f"Forgot the code, batteries dead, lost the override key, or the {n} safe box won't open even with the right code: what to try first, and how Uncle Thomas, who trained in safe opening in the USA (ALOA and SAVTA), can open it.",
                ["US-trained (ALOA & SAVTA)", "24/7 islandwide", "Ownership checked"]) +
                f'''<section class="section"><div class="container narrow prose">
<p><strong>The short answer:</strong> {short}</p>
<h2>{n} safes in Singapore</h2>
<p>{b["about"]}</p>
<h2>{n} safe battery dead? How to open it</h2>
<p>{b["battery"]}</p>
<h2>{n} safe override key</h2>
<p>{b["key"]}</p>
<h2>Forgot the password on your {n} safe box?</h2>
<p>{b["forgot"]}</p>
<h2>How to change or reset the code on {C.a_(n)} safe</h2>
<p>{b["code"]}</p>
<h2>{n} safe won't open with the correct code?</h2>
<p>{b["quirk"]} More causes: <a href="~/guides/safe-wont-open-correct-code/">safe won't open with the correct code</a>.</p>
{brand_extra.sections_html("safe", n)}<h2>A typical {n} call</h2>
<p>This is the kind of {n} call we often get: {SCENARIO.get(n, "")}</p>
{pic}{recent}
<h2>When to call a safe locksmith</h2>
<p>Call or WhatsApp {{PHONE}}, 24/7: safe opening from {{P_SAFE}}, priced from photos of the front and brand label, ownership checked first. More: <a href="~/safe-opening/">safe locksmith service</a> · <a href="~/safe-combination-change/">lock replacement</a> · <a href="~/safe-installation/">safe installation</a> · <a href="~/guides/safe-drilling-explained/">drilling explained</a>. Not affiliated with {n}.</p>
{src}
<p>Other safe brands: {others} · <a href="~/safe-opening/#brands">all safe brands</a></p>
</div></section>
<section class="section section-alt"><div class="container narrow">{x["faq_html"](faqs, f"{n} Safe FAQs")}</div></section>''' +
                x["cta_band"](f"{n} Safe Won't Open?"))
        svc = {"@type": "Service", "@id": C_.SITE + "/" + path + "#service",
               "name": f"{n} safe opening — Singapore", "serviceType": "Safe opening",
               "description": desc, "provider": {"@id": x["BUSINESS_ID"]},
               "areaServed": {"@type": "Country", "name": "Singapore"}, "url": C_.SITE + "/" + path}
        nodes = x["page_schema"](path, title, desc, crumbs, faqs=faqs, extra=[svc])
        x["render"](path, title, desc, body, nodes, priority="0.7")
