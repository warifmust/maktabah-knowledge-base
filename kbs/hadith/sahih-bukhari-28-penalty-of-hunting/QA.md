# QA Report: Sahih al-Bukhari, Book 28 (Penalty of Hunting while on Pilgrimage / Kitab Jaza' as-Sayd)

- **KB ID:** `sahih-bukhari-28-penalty-of-hunting` (`v1.0.0`)
- **Date Tested:** 2026-12-19
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-28 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `46 / 46` chunks (`46 / 46` distinct hadiths covering `1821-1866`, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Abu Qatada hunting a wild ass) | What happened when Abu Qatada (who was not in Ihram) hunted a wild ass while traveling with companions in Ihram during the year of Al-Hudaibiya? | Sahih al-Bukhari 1821 / 1822 (`'Abdullah bin Abu Qatada`) | ✅ | ✅ | Retrieved 1821 and 1822 with verbatim Arabic, English, narrator, and Sunnah.com URLs |
| 2 | Five animals a Muhrim is permitted to kill | What five kinds of animals is a Muhrim permitted to kill according to the Book of Penalty of Hunting while on Pilgrimage? | Sahih al-Bukhari 1828 / 1829 (`'Aisha` / `Ibn 'Umar`) | ✅ | ✅ | Retrieved 1828 and 1829 listing crow, kite, mouse, scorpion, and rabid dog |
| 3 | Sanctity of Makkah (trees, grass, hunting) | What did the Prophet (ﷺ) say about Makkah being a sanctuary, its trees, grass, and hunting? | Sahih al-Bukhari 1832 / 1833 / 1834 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1832-1834 (plus parallel 1349, 1587) with full Arabic and English citations |
| 4 | Prophet marrying Maimuna while in Ihram | What did Ibn Abbas narrate about the Prophet (ﷺ) marrying Maimuna in relation to Ihram? | Sahih al-Bukhari 1837 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1837 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 5 | Muhrim washing his head (Abu Aiyub demonstration) | How did Ibn Abbas and Al-Miswar bin Makhrama resolve their disagreement at Al-Abwa' about whether a Muhrim may wash his head? | Sahih al-Bukhari 1840 (`'Abdullah bin Hunain`) | ✅ | ✅ | Retrieved 1840 detailing Ibn Abbas and Al-Miswar asking Abu Aiyub Al-Ansari |
| 6 | Alternative garments if no Izar or sandals | In his sermon at Arafat, what did the Prophet (ﷺ) say a Muhrim may wear if he cannot find an Izar or sandals? | Sahih al-Bukhari 1841 / 1843 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1841 and 1843 permitting trousers and Khuffs cut below the ankles |
| 7 | Muhrim who fell from his mount and died at Arafat | What instructions did the Prophet (ﷺ) give for washing and shrouding the man in Ihram who fell from his mount and died at Arafat? | Sahih al-Bukhari 1849 / 1850 / 1851 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1849-1851 (plus parallel Funerals narrations) with washing/shrouding rules |
| 8 | End boundary (Vowing to walk on foot to the Ka'bah) | What did the Prophet (ﷺ) say about the old man and Uqba bin Amir's sister who vowed to walk on foot to the Ka'bah? | Sahih al-Bukhari 1865 / 1866 (`Anas` / `'Uqba bin 'Amir`) | ✅ | ✅ | Retrieved 1865 and 1866 (last two hadiths in Book 28) with exact rulings |
| 9 | Cross-lingual Malay (Wanita bermusafir tanpa mahram) | Menurut Kitab Jaza' as-Sayd (Book 28) dalam Sahih al-Bukhari, apakah hukum wanita bermusafir tanpa mahram? | Sahih al-Bukhari 1862 / 1864 (`Ibn 'Abbas` / `Qaza'a`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URLs |
| 10 | Out-of-scope grounding (Book 29: Virtues of Madinah) | According to the Book of Virtues of Madinah (Book 29), what did the Prophet (ﷺ) say about angels guarding the entrances of Madinah against plague and Ad-Dajjal? | Out of scope (Book 29 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Abu Qatada hunting a wild ass)</strong></summary>

**Query:** What happened when Abu Qatada (who was not in Ihram) hunted a wild ass while traveling with companions in Ihram during the year of Al-Hudaibiya?

**Agent Response:**

The event is reported in two relevant passages from Book 28, “Penalty of Hunting while on Pilgrimage,” in Sahih al-Bukhari: Hadith 1821 and Hadith 1822.

## Sahih al-Bukhari 1821

**Narrator:** Narrated `Abdullah bin Abu Qatada  
**Reference:** Sahih al-Bukhari 1821 | In-book reference: Book 28, Hadith 1 | https://sunnah.com/bukhari:1821  
**Source file/page:** sahih-bukhari-28-penalty-of-hunting.md, p.1

### Exact Arabic text

حَدَّثَنَا مُعَاذُ بْنُ فَضَالَةَ، حَدَّثَنَا هِشَامٌ، عَنْ يَحْيَى، عَنْ عَبْدِ اللَّهِ بْنِ أَبِي قَتَادَةَ، قَالَ انْطَلَقَ أَبِي عَامَ الْحُدَيْبِيَةِ فَأَحْرَمَ أَصْحَابُهُ، وَلَمْ يُحْرِمْ، وَحُدِّثَ النَّبِيُّ صلى الله عليه وسلم أَنَّ عَدُوًّا يَغْزُوهُ، فَانْطَلَقَ النَّبِيُّ صلى الله عليه وسلم، فَبَيْنَمَا أَنَا مَعَ أَصْحَابِهِ يَضْحَكُ بَعْضُهُمْ إِلَى بَعْضٍ، فَنَظَرْتُ فَإِذَا أَنَا بِحِمَارِ وَحْشٍ، فَحَمَلْتُ عَلَيْهِ، فَطَعَنْتُهُ، فَأَثْبَتُّهُ، وَاسْتَعَنْتُ بِهِمْ، فَأَبَوْا أَنْ يُعِينُونِي، فَأَكَلْنَا مِنْ لَحْمِهِ، وَخَشِينَا أَنْ نُقْتَطَعَ، فَطَلَبْتُ النَّبِيَّ صلى الله عليه وسلم أَرْفَعُ فَرَسِي شَأْوًا، وَأَسِيرُ شَأْوًا، فَلَقِيتُ رَجُلاً مِنْ بَنِي غِفَارٍ فِي جَوْفِ اللَّيْلِ قُلْتُ أَيْنَ تَرَكْتَ النَّبِيَّ صلى الله عليه وسلم قَالَ تَرَكْتُهُ بِتَعْهِنَ، وَهُوَ قَائِلٌ السُّقْيَا‏.‏ فَقُلْتُ يَا رَسُولَ اللَّهِ إِنَّ أَهْلَكَ يَقْرَءُونَ عَلَيْكَ السَّلاَمَ وَرَحْمَةَ اللَّهِ، إِنَّهُمْ قَدْ خَشُوا أَنْ يُقْتَطَعُوا دُونَكَ، فَانْتَظِرْهُمْ قُلْتُ يَا رَسُولَ اللَّهِ أَصَبْتُ حِمَارَ وَحْشٍ، وَعِنْدِي مِنْهُ فَاضِلَةٌ‏.‏ فَقَالَ لِلْقَوْمِ ‏ "‏ كُلُوا ‏"‏ وَهُمْ مُحْرِمُونَ‏.‏

### Exact English translation

Narrated `Abdullah bin Abu Qatada:
My father set out (for Mecca) in the year of Al-Hudaibiya, and his companions assumed Ihram, but he did not. At that time the Prophet (ﷺ) was informed that an enemy wanted to attack him, so the Prophet (ﷺ) proceeded onwards. While my father was among his companions, some of them laughed among themselves. (My father said), "I looked up and saw an onager. I attacked, stabbed and caught it. I then sought my companions' help but they refused to help me. (Later) we all ate its meat. We were afraid that we might be left behind (separated) from the Prophet (ﷺ) so I went in search of the Prophet (ﷺ) and made my horse to run at a galloping speed at times and let it go slow at an ordinary speed at other times till I met a man from the tribe of Bani Ghifar at midnight. I asked him, "Where did you leave the Prophet (ﷺ) ?" He replied, "I left him at Ta'hin and he had the intention of having the midday rest at As-Suqya. I followed the trace and joined the Prophet (ﷺ) and said, 'O Allah's Messenger (ﷺ)! Your people (companions) send you their compliments, and (ask for) Allah's Blessings upon you. They are afraid lest they may be left behind; so please wait for them.' I added, 'O Allah's Messenger (ﷺ)! I hunted an onager and some of its meat is with me. The Prophet (ﷺ) told the people to eat it though all of them were in the state of Ihram

**Source:** sahih-bukhari-28-penalty-of-hunting.md, p.1

---

## Sahih al-Bukhari 1822

**Narrator:** Narrated `Abdullah bin Abu Qatada  
**Reference:** Sahih al-Bukhari 1822 | In-book reference: Book 28, Hadith 2 | https://sunnah.com/bukhari:1822  
**Source file/page:** sahih-bukhari-28-penalty-of-hunting.md, p.1

### Exact Arabic text

حَدَّثَنَا سَعِيدُ بْنُ الرَّبِيعِ، حَدَّثَنَا عَلِيُّ بْنُ الْمُبَارَكِ، عَنْ يَحْيَى، عَنْ عَبْدِ اللَّهِ بْنِ أَبِي قَتَادَةَ، أَنَّ أَبَاهُ، حَدَّثَهُ قَالَ انْطَلَقْنَا مَعَ النَّبِيِّ صلى الله عليه وسلم عَامَ الْحُدَيْبِيَةِ فَأَحْرَمَ أَصْحَابُهُ، وَلَمْ أُحْرِمْ، فَأُنْبِئْنَا بِعَدُوٍّ بِغَيْقَةَ فَتَوَجَّهْنَا نَحْوَهُمْ، فَبَصُرَ أَصْحَابِي بِحِمَارِ وَحْشٍ، فَجَعَلَ بَعْضُهُمْ يَضْحَكُ إِلَى بَعْضٍ، فَنَظَرْتُ فَرَأَيْتُهُ فَحَمَلْتُ عَلَيْهِ الْفَرَسَ، فَطَعَنْتُهُ، فَأَثْبَتُّهُ، فَاسْتَعَنْتُهُمْ، فَأَبَوْا أَنْ يُعِينُونِي، فَأَكَلْنَا مِنْهُ، ثُمَّ لَحِقْتُ بِرَسُولِ اللَّهِ صلى الله عليه وسلم وَخَشِينَا أَنْ نُقْتَطَعَ، أَرْفَعُ فَرَسِي شَأْوًا، وَأَسِيرُ عَلَيْهِ شَأْوًا، فَلَقِيتُ رَجُلاً مِنْ بَنِي غِفَارٍ فِي جَوْفِ اللَّيْلِ فَقُلْتُ أَيْنَ تَرَكْتَ رَسُولَ اللَّهِ صلى الله عليه وسلم فَقَالَ تَرَكْتُهُ بِتَعْهِنَ وَهُوَ قَائِلٌ السُّقْيَا‏.‏ فَلَحِقْتُ بِرَسُولِ اللَّهِ صلى الله عليه وسلم حَتَّى أَتَيْتُهُ فَقُلْتُ يَا رَسُولَ اللَّهِ، إِنَّ أَصْحَابَكَ أَرْسَلُوا يَقْرَءُونَ عَلَيْكَ السَّلاَمَ وَرَحْمَةَ اللَّهِ وَبَرَكَاتِهِ، وَإِنَّهُمْ قَدْ خَشُوا أَنْ يَقْتَطِعَهُمُ الْعُدُوُّ دُونَكَ، فَانْظُرْهُمْ، فَفَعَلَ فَقُلْتُ يَا رَسُولَ اللَّهِ، إِنَّا اصَّدْنَا حِمَارَ وَحْشٍ، وَإِنَّ عِنْدَنَا فَاضِلَةً‏.‏ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم لأَصْحَابِهِ ‏ "‏ كُلُوا ‏"‏‏.‏ وَهُمْ مُحْرِمُونَ‏.‏

### Exact English translation

Narrated `Abdullah bin Abu Qatada:
That his father said "We proceeded with the Prophet (ﷺ) in the year of Al-Hudaibiya and his companions assumed Ihram but I did not. We were informed that some enemies were at Ghaiqa and so we went on towards them. My companions saw an onager and some of them started laughing among themselves. I looked and saw it. I chased it with my horse and stabbed and caught it. I wanted some help from my companions but they refused. (I slaughtered it all alone). We all ate from it (i.e. its meat). Then I followed Allah's Messenger (ﷺ) lest we should be left behind. At times I urged my horse to run at a galloping speed and at other times at an ordinary slow speed. On the way I met a man from the tribe of Bani Ghifar at midnight. I asked him where he had left Allah's Messenger (ﷺ) . The man replied that he had left the Prophet (ﷺ) at a place called Ta'hin and he had the intention of having the midday rest at As-Suqya. So, I followed Allah's Messenger (ﷺ) till I reached him and said, "O Allah's Messenger (ﷺ)! I have been sent by my companions who send you their greetings and compliments and ask for Allah's Mercy and Blessings upon you. They were afraid lest the enemy might intervene between you and them; so please wait for them." So he did. Then I said, "O Allah's Messenger (ﷺ)! We have hunted an onager and have some of it (i.e. its meat) left over." Allah's Messenger (ﷺ) told his companions to eat the meat although all of them were in a state of Ihram

**Source:** sahih-bukhari-28-penalty-of-hunting.md, p.1

---

## Direct answer from the retrieved passages

When Abu Qatada, who was not in Ihram, hunted a wild ass/onager while traveling with companions who were in Ihram during the year of Al-Hudaibiya:

- His companions had assumed Ihram, but Abu Qatada had not.  
  **Source:** Sahih al-Bukhari 1821, p.1; Sahih al-Bukhari 1822, p.1

- They were informed of an enemy threat, and the Prophet (ﷺ) proceeded onward.  
  **Source:** Sahih al-Bukhari 1821, p.1; Sahih al-Bukhari 1822, p.1

- Abu Qatada saw a wild ass/onager, attacked it, stabbed it, and caught it.  
  **Source:** Sahih al-Bukhari 1821, p.1; Sahih al-Bukhari 1822, p.1

- He sought help from his companions, but they refused to help him because they were in Ihram.  
  **Source:** Sahih al-Bukhari 1821, p.1; Sahih al-Bukhari 1822, p.1

- They ate from its meat.  
  **Source:** Sahih al-Bukhari 1821, p.1; Sahih al-Bukhari 1822, p.1

- Fearing that they might be cut off from or left behind by the Prophet (ﷺ), Abu Qatada went in search of him.  
  **Source:** Sahih al-Bukhari 1821, p.1; Sahih al-Bukhari 1822, p.1

- At midnight, he met a man from the tribe of Bani Ghifar and asked where he had left the Prophet (ﷺ). The man said he had left him at Ta'hin, intending to rest at midday at As-Suqya.  
  **Source:** Sahih al-Bukhari 1821, p.1; Sahih al-Bukhari 1822, p.1

- Abu Qatada reached the Prophet (ﷺ), conveyed his companions’ greetings and request that the Prophet wait for them because they feared being separated from him.  
  **Source:** Sahih al-Bukhari 1821, p.1; Sahih al-Bukhari 1822, p.1

- He also informed the Prophet (ﷺ) that they had hunted a wild ass/onager and had leftover meat.  
  **Source:** Sahih al-Bukhari 1821, p.1; Sahih al-Bukhari 1822, p.1

- The Prophet (ﷺ) told the companions to eat the meat, although they were in Ihram.  
  **Source:** Sahih al-Bukhari 1821, p.1; Sahih al-Bukhari 1822, p.1

</details>

<details>
<summary><strong>Test 2: Five animals a Muhrim is permitted to kill</strong></summary>

**Query:** What five kinds of animals is a Muhrim permitted to kill according to the Book of Penalty of Hunting while on Pilgrimage?

**Agent Response:**

The five kinds of animals a Muhrim is permitted to kill are:

1. the crow  
2. the kite  
3. the mouse  
4. the scorpion  
5. the rabid dog  

These are listed in the following hadiths from the Book of Penalty of Hunting while on Pilgrimage:

---

### Sahih al-Bukhari 1828

**Book:** 28 - Penalty of Hunting while on Pilgrimage (كتاب جزاء الصيد)  
**Narrator:** Narrated Hafsa  
**Reference:** Sahih al-Bukhari 1828 | In-book reference: Book 28, Hadith 8 | https://sunnah.com/bukhari:1828 | (sahih-bukhari-28-penalty-of-hunting.md, p.1)

**Arabic text:**

حَدَّثَنَا أَصْبَغُ، قَالَ أَخْبَرَنِي عَبْدُ اللَّهِ بْنُ وَهْبٍ، عَنْ يُونُسَ، عَنِ ابْنِ شِهَابٍ، عَنْ سَالِمٍ، قَالَ قَالَ عَبْدُ اللَّهِ بْنُ عُمَرَ ـ رضى الله عنهما ـ قَالَتْ حَفْصَةُ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ خَمْسٌ مِنَ الدَّوَابِّ لاَ حَرَجَ عَلَى مَنْ قَتَلَهُنَّ الْغُرَابُ وَالْحِدَأَةُ وَالْفَأْرَةُ وَالْعَقْرَبُ وَالْكَلْبُ الْعَقُورُ ‏"‏‏.‏

**English translation:**

Narrated Hafsa:Allah's Messenger (ﷺ) said, "It is not sinful (of a Muhrim) to kill five kinds of animals, namely: the crow, the kite, the mouse, the scorpion and the rabid dog

---

### Sahih al-Bukhari 1829

**Book:** 28 - Penalty of Hunting while on Pilgrimage (كتاب جزاء الصيد)  
**Narrator:** Narrated Aisha  
**Reference:** Sahih al-Bukhari 1829 | In-book reference: Book 28, Hadith 9 | https://sunnah.com/bukhari:1829 | (sahih-bukhari-28-penalty-of-hunting.md, p.1)

**Arabic text:**

حَدَّثَنَا يَحْيَى بْنُ سُلَيْمَانَ، قَالَ حَدَّثَنِي ابْنُ وَهْبٍ، قَالَ أَخْبَرَنِي يُونُسُ، عَنِ ابْنِ شِهَابٍ، عَنْ عُرْوَةَ، عَنْ عَائِشَةَ ـ رضى الله عنها ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ خَمْسٌ مِنَ الدَّوَابِّ كُلُّهُنَّ فَاسِقٌ، يَقْتُلُهُنَّ فِي الْحَرَمِ الْغُرَابُ وَالْحِدَأَةُ وَالْعَقْرَبُ وَالْفَأْرَةُ وَالْكَلْبُ الْعَقُورُ ‏"‏‏.‏

**English translation:**

Narrated Aisha:Allah's Messenger (ﷺ) said, "Five kinds of animals are harmful and could be killed in the Haram (Sanctuary). These are: the crow, the kite, the scorpion, the mouse and the rabid dog

</details>

<details>
<summary><strong>Test 3: Sanctity of Makkah (trees, grass, hunting)</strong></summary>

**Query:** What did the Prophet (ﷺ) say about Makkah being a sanctuary, its trees, grass, and hunting?

**Agent Response:**

Based only on the retrieved passages from Sahih al-Bukhari, the Prophet (ﷺ) said that Allah made Mecca/Makkah a sanctuary, prohibited cutting its trees/shrubs/vegetation, prohibited chasing or disturbing its game, and allowed fighting there only for a few hours. The exception mentioned for grass is Al-Idhkhir.

---

## Summary of what the Prophet (ﷺ) said

- Allah, not people, made Mecca a sanctuary; a believer must not shed blood there or cut down its trees; if someone argues that fighting there is permissible because the Prophet fought there, say that Allah allowed His Apostle and did not allow others; the Prophet was allowed only for a few hours on the day of conquest, and its sanctity is valid as it was before [Sahih al-Bukhari 1832, Book 28, Hadith 12, sahih-bukhari-28-penalty-of-hunting.md, p.1].

- Allah made Mecca a sanctuary; it was a sanctuary before the Prophet and will be so after him; it was made legal for him to fight in it for a few hours of the day; none is allowed to uproot its thorny shrubs, cut its trees, chase its game, or pick up its fallen things except by a person who announces it publicly; Al-Abbas asked for an exception for Al-Idhkhir for goldsmiths and graves, and the Prophet added “Except Al-Idhkhir” [Sahih al-Bukhari 1349, Book 23, Hadith 103, sahih-bukhari-23-funerals.md, p.1].

- Allah made Mecca a sanctuary; it was not lawful for anyone before the Prophet nor for anyone after him; it was made legal for him only for a few hours of a day; it is not allowed to uproot its shrubs, cut its trees, chase or disturb its game, or pick up its luqata/fallen things except by a person who announces it publicly; Al-Abbas asked for an exception for Al-Idhkhir, described as a kind of grass, for goldsmiths and graves, and the Prophet said, “Except Al-Idhkhir”; Ikrima explained that “chasing or disturbing” the game means driving it out of the shade so that one occupies its place [Sahih al-Bukhari 1833, Book 28, Hadith 13, sahih-bukhari-28-penalty-of-hunting.md, p.1].

- On the day of the conquest of Mecca, the Prophet said that Allah made this place a sanctuary since the creation of the heavens and the earth; it will remain a sanctuary till the Day of Resurrection; fighting was not permissible in it for anyone before him, and even for him it was allowed only for a portion of a day; its thorns should not be uprooted, its game should not be chased, its luqata/fallen things should not be picked up except by one who announces them publicly, and its vegetation, including grass, should not be cut; Al-Abbas asked for an exception for Al-Idhkhir for blacksmiths and domestic purposes, and the Prophet said, “Except Al-Idhkhir” [Sahih al-Bukhari 1834, Book 28, Hadith 14, sahih-bukhari-28-penalty-of-hunting.md, p.1].

- On the Day of the Conquest of Mecca, Allah’s Messenger said that Allah made this town a sanctuary; its thorny bushes should not be cut, its game should not be chased, and its fallen things should not be picked up except by one who would announce it publicly [Sahih al-Bukhari 1587, Book 25, Hadith 73, sahih-bukhari-25-hajj.md, p.1].

---

## Exact Arabic text and English translation from the retrieved passages

### 1. Sahih al-Bukhari 1832

**Narrator:** Narrated Sa`id bin Abu Sa`id Al-Maqburi, from Abu Shuraih Al-`Adawi  
**Reference:** Sahih al-Bukhari 1832 | In-book reference: Book 28, Hadith 12 | https://sunnah.com/bukhari:1832 | source: sahih-bukhari-28-penalty-of-hunting.md, p.1

**Arabic:**
```text
حَدَّثَنَا قُتَيْبَةُ، حَدَّثَنَا اللَّيْثُ، عَنْ سَعِيدِ بْنِ أَبِي سَعِيدٍ الْمَقْبُرِيِّ، عَنْ أَبِي شُرَيْحٍ الْعَدَوِيِّ، أَنَّهُ قَالَ لِعَمْرِو بْنِ سَعِيدٍ، وَهُوَ يَبْعَثُ الْبُعُوثَ إِلَى مَكَّةَ ائْذَنْ لِي أَيُّهَا الأَمِيرُ أُحَدِّثْكَ قَوْلاً قَامَ بِهِ رَسُولُ اللَّهِ صلى الله عليه وسلم لِلْغَدِ مِنْ يَوْمِ الْفَتْحِ، فَسَمِعَتْهُ أُذُنَاىَ، وَوَعَاهُ قَلْبِي، وَأَبْصَرَتْهُ عَيْنَاىَ حِينَ تَكَلَّمَ بِهِ، إِنَّهُ حَمِدَ اللَّهَ، وَأَثْنَى عَلَيْهِ، ثُمَّ قَالَ ‏ "‏ إِنَّ مَكَّةَ حَرَّمَهَا اللَّهُ وَلَمْ يُحَرِّمْهَا النَّاسُ، فَلاَ يَحِلُّ لاِمْرِئٍ يُؤْمِنُ بِاللَّهِ وَالْيَوْمِ الآخِرِ أَنْ يَسْفِكَ بِهَا دَمًا وَلاَ يَعْضُدَ بِهَا شَجَرَةً، فَإِنْ أَحَدٌ تَرَخَّصَ لِقِتَالِ رَسُولِ اللَّهِ صلى الله عليه وسلم فَقُولُوا لَهُ إِنَّ اللَّهَ أَذِنَ لِرَسُولِهِ صلى الله عليه وسلم وَلَمْ يَأْذَنْ لَكُمْ، وَإِنَّمَا أَذِنَ لِي سَاعَةً مِنْ نَهَارٍ، وَقَدْ عَادَتْ حُرْمَتُهَا الْيَوْمَ كَحُرْمَتِهَا بِالأَمْسِ، وَلْيُبَلِّغِ الشَّاهِدُ الْغَائِبَ ‏"‏‏.‏ فَقِيلَ لأَبِي شُرَيْحٍ مَا قَالَ لَكَ عَمْرٌو قَالَ أَنَا أَعْلَمُ بِذَلِكَ مِنْكَ يَا أَبَا شُرَيْحٍ، إِنَّ الْحَرَمَ لاَ يُعِيذُ عَاصِيًا، وَلاَ فَارًّا بِدَمٍ، وَلاَ فَارًّا بِخَرْبَةٍ‏.‏ خَرْبَةٌ بَلِيَّةٌ‏.‏
```

**English translation:**
```text
Narrated Sa`id bin Abu Sa`id Al-Maqburi:Abu Shuraih, Al-`Adawi said that he had said to `Amr bin Sa`id when he was sending the troops to Mecca (to fight `Abdullah bin Az-Zubair), "O Chief! Allow me to tell you what Allah's Messenger (ﷺ) said on the day following the Conquest of Mecca. My ears heard that and my heart understood it thoroughly and I saw with my own eyes the Prophet (ﷺ) when he, after Glorifying and Praising Allah, started saying, 'Allah, not the people, made Mecca a sanctuary, so anybody who has belief in Allah and the Last Day should neither shed blood in it, nor should he cut down its trees. If anybody tells (argues) that fighting in it is permissible on the basis that Allah's Messenger (ﷺ) did fight in Mecca, say to him, 'Allah allowed His Apostle and did not allow you.' "Allah allowed me only for a few hours on that day (of the conquest) and today its sanctity is valid as it was before. So, those who are present should inform those who are absent (concerning this fact." Abu Shuraih was asked, "What did `Amr reply?" He said, (`Amr said) 'O Abu Shuraih! I know better than you in this respect Mecca does not give protection to a sinner, a murderer or a thief
```

---

### 2. Sahih al-Bukhari 1349

**Narrator:** Narrated Ibn `Abbas  
**Reference:** Sahih al-Bukhari 1349 | In-book reference: Book 23, Hadith 103 | https://sunnah.com/bukhari:1349 | source: sahih-bukhari-23-funerals.md, p.1

**Arabic:**
```text
حَدَّثَنَا مُحَمَّدُ بْنُ عَبْدِ اللَّهِ بْنِ حَوْشَبٍ، حَدَّثَنَا عَبْدُ الْوَهَّابِ، حَدَّثَنَا خَالِدٌ، عَنْ عِكْرِمَةَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏"‏ حَرَّمَ اللَّهُ مَكَّةَ، فَلَمْ تَحِلَّ لأَحَدٍ قَبْلِي وَلاَ لأَحَدٍ بَعْدِي، أُحِلَّتْ لِي سَاعَةً مِنْ نَهَارٍ، لاَ يُخْتَلَى خَلاَهَا، وَلاَ يُعْضَدُ شَجَرُهَا، وَلاَ يُنَفَّرُ صَيْدُهَا، وَلاَ تُلْتَقَطُ لُقَطَتُهَا إِلاَّ لِمُعَرِّفٍ ‏"‏‏.‏ فَقَالَ الْعَبَّاسُ ـ رضى الله عنه ـ إِلاَّ الإِذْخِرَ لِصَاغَتِنَا وَقُبُورِنَا‏.‏ فَقَالَ ‏"‏ إِلاَّ الإِذْخِرَ ‏"‏‏.‏ وَقَالَ أَبُو هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم ‏"‏ لِقُبُورِنَا وَبُيُوتِنَا ‏"‏‏.‏ وَقَالَ أَبَانُ بْنُ صَالِحٍ عَنِ الْحَسَنِ بْنِ مُسْلِمٍ، عَنْ صَفِيَّةَ بِنْتِ شَيْبَةَ، سَمِعْتُ النَّبِيَّ صلى الله عليه وسلم مِثْلَهُ‏.‏ وَقَالَ مُجَاهِدٌ عَنْ طَاوُسٍ عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ لِقَيْنِهِمْ وَبُيُوتِهِمْ‏.‏
```

**English translation:**
```text
Narrated Ibn `Abbas:The Prophet (ﷺ) said, "Allah has made Mecca a sanctuary (sacred place) and it was a sanctuary before me and will be so after me. It was made legal for me (to fight in it) for a few hours of the day. None is allowed to uproot its thorny shrubs or to cut its trees or to chase its game or to pick up its fallen things except by a person who announces it publicly." On that Al-Abbas said (to the Prophet), "Except Al- Idhkhir for our goldsmiths and for our graves." And so the Prophet (ﷺ) added, "Except Al-Idhkhir. " And Abu Huraira narrated that the Prophet (ﷺ) said, "Except Al-Idhkhir for our graves and houses." And Ibn `Abbas said, "For their goldsmiths and houses
```

---

### 3. Sahih al-Bukhari 1833

**Narrator:** Narrated Ibn `Abbas  
**Reference:** Sahih al-Bukhari 1833 | In-book reference: Book 28, Hadith 13 | https://sunnah.com/bukhari:1833 | source: sahih-bukhari-28-penalty-of-hunting.md, p.1

**Arabic:**
```text
حَدَّثَنَا مُحَمَّدُ بْنُ الْمُثَنَّى، حَدَّثَنَا عَبْدُ الْوَهَّابِ، حَدَّثَنَا خَالِدٌ، عَنْ عِكْرِمَةَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ أَنَّ النَّبِيَّ صلى الله عليه وسلم قَالَ ‏"‏ إِنَّ اللَّهَ حَرَّمَ مَكَّةَ، فَلَمْ تَحِلَّ لأَحَدٍ قَبْلِي، وَلاَ تَحِلُّ لأَحَدٍ بَعْدِي، وَإِنَّمَا أُحِلَّتْ لِي سَاعَةً مِنْ نَهَارٍ، لاَ يُخْتَلَى خَلاَهَا، وَلاَ يُعْضَدُ شَجَرُهَا، وَلاَ يُنَفَّرُ صَيْدُهَا، وَلاَ تُلْتَقَطُ لُقَطَتُهَا إِلاَّ لِمُعَرِّفٍ ‏"‏‏.‏ وَقَالَ الْعَبَّاسُ يَا رَسُولَ اللَّهِ‏.‏ إِلاَّ الإِذْخِرَ لِصَاغَتِنَا وَقُبُورِنَا‏.‏ فَقَالَ ‏"‏ إِلاَّ الإِذْخِرَ ‏"‏‏.‏ وَعَنْ خَالِدٍ عَنْ عِكْرِمَةَ قَالَ هَلْ تَدْرِي مَا لاَ يُنَفَّرُ صَيْدُهَا هُوَ أَنْ يُنَحِّيَهُ مِنَ الظِّلِّ، يَنْزِلُ مَكَانَهُ‏.‏
```

**English translation:**
```text
Narrated Ibn `Abbas:"The Prophet (ﷺ) said, 'Allah has made Mecca, a sanctuary, so it was a sanctuary before me and will continue to be a sanctuary after me. It was made legal for me (i.e. I was allowed to fight in it) for a few hours of a day. It is not allowed to uproot its shrubs or to cut its trees, or to chase (or disturb) its game, or to pick up its luqata (fallen things) except by a person who would announce that (what he has found) publicly.' Al-`Abbas said, 'O Allah's Messenger (ﷺ)! Except Al-Idhkhir (a kind of grass) (for it is used) by our goldsmiths and for our graves.' The Prophet (ﷺ) then said, 'Except Al-Idhkhir.' " `Ikrima said, 'Do you know what "chasing or disturbing" the game means? It means driving it out of the shade to occupy its place
```

---

### 4. Sahih al-Bukhari 1834

**Narrator:** Narrated Ibn `Abbas  
**Reference:** Sahih al-Bukhari 1834 | In-book reference: Book 28, Hadith 14 | https://sunnah.com/bukhari:1834 | source: sahih-bukhari-28-penalty-of-hunting.md, p.1

**Arabic:**
```text
حَدَّثَنَا عُثْمَانُ بْنُ أَبِي شَيْبَةَ، حَدَّثَنَا جَرِيرٌ، عَنْ مَنْصُورٍ، عَنْ مُجَاهِدٍ، عَنْ طَاوُسٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم يَوْمَ افْتَتَحَ مَكَّةَ ‏"‏ لاَ هِجْرَةَ وَلَكِنْ جِهَادٌ وَنِيَّةٌ، وَإِذَا اسْتُنْفِرْتُمْ فَانْفِرُوا، فَإِنَّ هَذَا بَلَدٌ حَرَّمَ اللَّهُ يَوْمَ خَلَقَ السَّمَوَاتِ وَالأَرْضَ، وَهُوَ حَرَامٌ بِحُرْمَةِ اللَّهِ إِلَى يَوْمِ الْقِيَامَةِ، وَإِنَّهُ لَمْ يَحِلَّ الْقِتَالُ فِيهِ لأَحَدٍ قَبْلِي، وَلَمْ يَحِلَّ لِي إِلاَّ سَاعَةً مِنْ نَهَارٍ، فَهُوَ حَرَامٌ بِحُرْمَةِ اللَّهِ إِلَى يَوْمِ الْقِيَامَةِ، لاَ يُعْضَدُ شَوْكُهُ، وَلاَ يُنَفَّرُ صَيْدُهُ، وَلاَ يَلْتَقِطُ لُقَطَتَهُ إِلاَّ مَنْ عَرَّفَهَا، وَلاَ يُخْتَلَى خَلاَهَا ‏"‏‏.‏ قَالَ الْعَبَّاسُ يَا رَسُولَ اللَّهِ‏.‏ إِلاَّ الإِذْخِرَ، فَإِنَّهُ لِقَيْنِهِمْ وَلِبُيُوتِهِمْ‏.‏ قَالَ قَالَ ‏"‏ إِلاَّ الإِذْخِرَ ‏"‏‏.‏
```

**English translation:**
```text
Narrated Ibn `Abbas:On the day of the conquest of Mecca, the Prophet (ﷺ) said, "There is no more emigration (from Mecca) but Jihad and intentions, and whenever you are called for Jihad, you should go immediately. No doubt, Allah has made this place (Mecca) a sanctuary since the creation of the heavens and the earth and will remain a sanctuary till the Day of Resurrection as Allah has ordained its sanctity. Fighting was not permissible in it for anyone before me, and even for me it was allowed only for a portion of a day. So, it is a sanctuary with Allah's sanctity till the Day of Resurrection. Its thorns should not be uprooted and its game should not be chased; and its luqata (fallen things) should not be picked up except by one who would announce that publicly, and its vegetation (grass etc.) should not be cut." Al-`Abbas said, "O Allah's Messenger (ﷺ)! Except Al-Idhkhir, (for it is used by their blacksmiths and for their domestic purposes)." So, the Prophet (ﷺ) said, "Except Al-Idhkhir
```

---

### 5. Sahih al-Bukhari 1587

**Narrator:** Narrated Ibn `Abbas  
**Reference:** Sahih al-Bukhari 1587 | In-book reference: Book 25, Hadith 73 | https://sunnah.com/bukhari:1587 | source: sahih-bukhari-25-hajj.md, p.1

**Arabic:**
```text
حَدَّثَنَا عَلِيُّ بْنُ عَبْدِ اللَّهِ، حَدَّثَنَا جَرِيرُ بْنُ عَبْدِ الْحَمِيدِ، عَنْ مَنْصُورٍ، عَنْ مُجَاهِدٍ، عَنْ طَاوُسٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم يَوْمَ فَتْحِ مَكَّةَ ‏ "‏ إِنَّ هَذَا الْبَلَدَ حَرَّمَهُ اللَّهُ، لاَ يُعْضَدُ شَوْكُهُ، وَلاَ يُنَفَّرُ صَيْدُهُ، وَلاَ يَلْتَقِطُ لُقَطَتَهُ إِلاَّ مَنْ عَرَّفَهَا ‏"‏‏.‏
```

**English translation:**
```text
Narrated Ibn `Abbas:On the Day of the Conquest of Mecca, Allah's Messenger (ﷺ) said, "Allah has made this town a sanctuary. Its thorny bushes should not be cut, its game should not be chased, and its fallen things should not be picked up except by one who would announce it publicly
```

</details>

<details>
<summary><strong>Test 4: Prophet marrying Maimuna while in Ihram</strong></summary>

**Query:** What did Ibn Abbas narrate about the Prophet (ﷺ) marrying Maimuna in relation to Ihram?

**Agent Response:**

According to the retrieved knowledge base, Ibn `Abbas narrated that the Prophet (ﷺ) married Maimuna while he was in the state of Ihram, and the English translation adds that only the ceremonies of marriage were held.

- **Hadith number:** Sahih al-Bukhari 1837  
- **Book:** 28 - Penalty of Hunting while on Pilgrimage (كتاب جزاء الصيد)  
- **In-book reference:** Book 28, Hadith 17  
- **Narrator:** Narrated Ibn `Abbas  
- **Reference URL:** https://sunnah.com/bukhari:1837  
- **Source page:** (sahih-bukhari-28-penalty-of-hunting.md, p.1)  

**English translation:**  
Narrated Ibn `Abbas:  
The Prophet (ﷺ) married Maimuna while he was in the state of Ihram, (only the ceremonies of marriage were held)  

**Exact Arabic text:**  
حَدَّثَنَا أَبُو الْمُغِيرَةِ عَبْدُ الْقُدُّوسِ بْنُ الْحَجَّاجِ، حَدَّثَنَا الأَوْزَاعِيُّ، حَدَّثَنِي عَطَاءُ بْنُ أَبِي رَبَاحٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ أَنَّ النَّبِيَّ صلى الله عليه وسلم تَزَوَّجَ مَيْمُونَةَ وَهُوَ مُحْرِمٌ‏.‏

</details>

<details>
<summary><strong>Test 5: Muhrim washing his head (Abu Aiyub demonstration)</strong></summary>

**Query:** How did Ibn Abbas and Al-Miswar bin Makhrama resolve their disagreement at Al-Abwa' about whether a Muhrim may wash his head?

**Agent Response:**

They addressed the disagreement by asking Abu Aiyub Al-Ansari how the Prophet ﷺ used to wash his head while in Ihram; Abu Aiyub then demonstrated it by pouring water on his head and moving his hands over his head from back to front and front to back, saying he had seen the Prophet ﷺ doing likewise.

Exact Arabic text:
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ زَيْدِ بْنِ أَسْلَمَ، عَنْ إِبْرَاهِيمَ بْنِ عَبْدِ اللَّهِ بْنِ حُنَيْنٍ، عَنْ أَبِيهِ، أَنَّ عَبْدَ اللَّهِ بْنَ الْعَبَّاسِ، وَالْمِسْوَرَ بْنَ مَخْرَمَةَ، اخْتَلَفَا بِالأَبْوَاءِ، فَقَالَ عَبْدُ اللَّهِ بْنُ عَبَّاسٍ يَغْسِلُ الْمُحْرِمُ رَأْسَهُ‏.‏ وَقَالَ الْمِسْوَرُ لاَ يَغْسِلُ الْمُحْرِمُ رَأْسَهُ‏.‏ فَأَرْسَلَنِي عَبْدُ اللَّهِ بْنُ الْعَبَّاسِ إِلَى أَبِي أَيُّوبَ الأَنْصَارِيِّ، فَوَجَدْتُهُ يَغْتَسِلُ بَيْنَ الْقَرْنَيْنِ، وَهُوَ يُسْتَرُ بِثَوْبٍ، فَسَلَّمْتُ عَلَيْهِ فَقَالَ مَنْ هَذَا فَقُلْتُ أَنَا عَبْدُ اللَّهِ بْنُ حُنَيْنٍ، أَرْسَلَنِي إِلَيْكَ عَبْدُ اللَّهِ بْنُ الْعَبَّاسِ، أَسْأَلُكَ كَيْفَ كَانَ رَسُولُ اللَّهِ صلى الله عليه وسلم يَغْسِلُ رَأْسَهُ، وَهُوَ مُحْرِمٌ، فَوَضَعَ أَبُو أَيُّوبَ يَدَهُ عَلَى الثَّوْبِ، فَطَأْطَأَهُ حَتَّى بَدَا لِي رَأْسُهُ ثُمَّ قَالَ لإِنْسَانٍ يَصُبُّ عَلَيْهِ اصْبُبْ‏.‏ فَصَبَّ عَلَى رَأْسِهِ، ثُمَّ حَرَّكَ رَأْسَهُ بِيَدَيْهِ فَأَقْبَلَ بِهِمَا وَأَدْبَرَ وَقَالَ هَكَذَا رَأَيْتُهُ صلى الله عليه وسلم يَفْعَلُ‏.‏

English translation:
Narrated `Abdullah bin Hunain:`Abdullah bin Al-Abbas and Al-Miswar bin Makhrama differed at Al-Abwa'; Ibn `Abbas said that a Muhrim could wash his head; while Al-Miswar maintained that he should not do so. `Abdullah bin `Abbas sent me to Abu Aiyub Al-Ansari and I found him bathing between the two wooden posts (of the well) and was screened with a sheet of cloth. I greeted him and he asked who I was. I replied, "I am `Abdullah bin Hunain and I have been sent to you by Ibn `Abbas to ask you how Allah's Messenger (ﷺ) used to wash his head while in the state of Ihram." Abu Aiyub Al-Ansari caught hold of the sheet of cloth and lowered it till his head appeared before me, and then told somebody to pour water on his head. He poured water on his head, and he (Abu Aiyub) rubbed his head with his hands by bringing them from back to front and from front to back and said, "I saw the Prophet (ﷺ) doing like this

Narrator: Narrated `Abdullah bin Hunain

Hadith number: Sahih al-Bukhari 1840

Reference: Sahih al-Bukhari 1840 | In-book reference: Book 28, Hadith 20 | https://sunnah.com/bukhari:1840

Source and page: sahih-bukhari-28-penalty-of-hunting.md, p.1

</details>

<details>
<summary><strong>Test 6: Alternative garments if no Izar or sandals</strong></summary>

**Query:** In his sermon at Arafat, what did the Prophet (ﷺ) say a Muhrim may wear if he cannot find an Izar or sandals?

**Agent Response:**

In his sermon at `Arafat, the Prophet (ﷺ) said that a Muhrim who cannot find an Izar may wear trousers, and if he cannot find sandals/slippers he may wear Khuffs; the English translation of the Arafat sermon narration states that the Khuffs must be cut short below the ankles.

Evidence from the knowledge base:

1. Sahih al-Bukhari 1841  
Book: 28 - Penalty of Hunting while on Pilgrimage (كتاب جزاء الصيد)  
Narrator: Narrated Ibn `Abbas  
Reference: Sahih al-Bukhari 1841 | In-book reference: Book 28, Hadith 21 | https://sunnah.com/bukhari:1841 | Source: sahih-bukhari-28-penalty-of-hunting.md, p.1  

Arabic:
حَدَّثَنَا أَبُو الْوَلِيدِ، حَدَّثَنَا شُعْبَةُ، قَالَ أَخْبَرَنِي عَمْرُو بْنُ دِينَارٍ، سَمِعْتُ جَابِرَ بْنَ زَيْدٍ، سَمِعْتُ ابْنَ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ سَمِعْتُ النَّبِيَّ صلى الله عليه وسلم يَخْطُبُ بِعَرَفَاتٍ ‏ "‏ مَنْ لَمْ يَجِدِ النَّعْلَيْنِ فَلْيَلْبَسِ الْخُفَّيْنِ، وَمَنْ لَمْ يَجِدْ إِزَارًا فَلْيَلْبَسْ سَرَاوِيلَ ‏"‏‏.‏ لِلْمُحْرِمِ‏.‏

English:
Narrated Ibn `Abbas:I heard the Prophet (ﷺ) delivering a sermon at `Arafat saying, "If a Muhrim does not find slippers, he could wear Khuffs (socks made from thick fabric or leather, but he has to cut short the Khuffs below the ankles), and if he does not find an Izar (a waist sheet for wrapping the lower half of the body) he could wear trousers

2. Sahih al-Bukhari 1843  
Book: 28 - Penalty of Hunting while on Pilgrimage (كتاب جزاء الصيد)  
Narrator: Narrated Ibn `Abbas  
Reference: Sahih al-Bukhari 1843 | In-book reference: Book 28, Hadith 23 | https://sunnah.com/bukhari:1843 | Source: sahih-bukhari-28-penalty-of-hunting.md, p.1  

Arabic:
حَدَّثَنَا آدَمُ، حَدَّثَنَا شُعْبَةُ، حَدَّثَنَا عَمْرُو بْنُ دِينَارٍ، عَنْ جَابِرِ بْنِ زَيْدٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ خَطَبَنَا النَّبِيُّ صلى الله عليه وسلم بِعَرَفَاتٍ فَقَالَ ‏ "‏ مَنْ لَمْ يَجِدِ الإِزَارَ فَلْيَلْبَسِ السَّرَاوِيلَ، وَمَنْ لَمْ يَجِدِ النَّعْلَيْنِ فَلْيَلْبَسِ الْخُفَّيْنِ ‏"‏‏.‏

English:
Narrated Ibn `Abbas:The Prophet (ﷺ) delivered a sermon at `Arafat and said, "Whoever does not get an Izar can wear trousers, and whoever cannot get a pair of shoes can wear Khuffs (socks made from thick fabric or leather)

</details>

<details>
<summary><strong>Test 7: Muhrim who fell from his mount and died at Arafat</strong></summary>

**Query:** What instructions did the Prophet (ﷺ) give for washing and shrouding the man in Ihram who fell from his mount and died at Arafat?

**Agent Response:**

The Prophet (ﷺ) instructed that the man be washed with water and Sidr, shrouded in two pieces of cloth, not perfumed, and that his head not be covered; he will be resurrected on the Day of Resurrection saying “Labbaik” / reciting Talbiya.

The retrieved passages report this incident in several variants. The Arafat report most directly matching the question is:

- **Narrator:** Ibn `Abbas  
- **Hadith number/reference:** Sahih al-Bukhari 1268 | In-book reference: Book 23, Hadith 29 | https://sunnah.com/bukhari:1268  
- **Source/page:** sahih-bukhari-23-funerals.md, p.1  
- **English translation:** Narrated Ibn `Abbas:A man fell from his Mount and died while he was with the Prophet (ﷺ) at `Arafat. The Prophet (ﷺ) said, "Wash him with water and Sidr and shroud him in two pieces of cloth and neither perfume him nor cover his head, for he will be resurrected on the Day of Resurrection saying, 'Labbaik
- **Arabic text:** حَدَّثَنَا مُسَدَّدٌ، حَدَّثَنَا حَمَّادُ بْنُ زَيْدٍ، عَنْ عَمْرٍو، وَأَيُّوبَ، عَنْ سَعِيدِ بْنِ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهم ـ قَالَ كَانَ رَجُلٌ وَاقِفٌ مَعَ النَّبِيِّ صلى الله عليه وسلم بِعَرَفَةَ فَوَقَعَ عَنْ رَاحِلَتِهِ ـ قَالَ أَيُّوبُ فَوَقَصَتْهُ، وَقَالَ عَمْرٌو فَأَقْصَعَتْهُ ـ فَمَاتَ فَقَالَ ‏ "‏ اغْسِلُوهُ بِمَاءٍ وَسِدْرٍ، وَكَفِّنُوهُ فِي ثَوْبَيْنِ، وَلاَ تُحَنِّطُوهُ وَلاَ تُخَمِّرُوا رَأْسَهُ، فَإِنَّهُ يُبْعَثُ يَوْمَ الْقِيَامَةِ ـ قَالَ أَيُّوبُ يُلَبِّي، وَقَالَ عَمْرٌو ـ مُلَبِّيًا ‏"‏‏.‏

Supporting exact reports from the retrieved knowledge base:

1. **Sahih al-Bukhari 1266**  
   - **Narrator:** Ibn `Abbas  
   - **Reference:** Sahih al-Bukhari 1266 | In-book reference: Book 23, Hadith 27 | https://sunnah.com/bukhari:1266  
   - **Source/page:** sahih-bukhari-23-funerals.md, p.1  
   - **English translation:** Narrated Ibn `Abbas:While a man was at `Arafat (for Hajj) with Allah's Messenger (ﷺ), he fell down from his Mount and broke his neck (and died). So Allah's Messenger (ﷺ) said, "Wash him with water and Sidr and shroud him in two pieces of cloth and neither perfume him nor cover his head, for Allah will resurrect him on the Day of Resurrection and he will be saying 'Labbaik
   - **Arabic text:** حَدَّثَنَا قُتَيْبَةُ، حَدَّثَنَا حَمَّادٌ، عَنْ أَيُّوبَ، عَنْ سَعِيدِ بْنِ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ بَيْنَمَا رَجُلٌ وَاقِفٌ مَعَ رَسُولِ اللَّهِ صلى الله عليه وسلم بِعَرَفَةَ إِذْ وَقَعَ مِنْ رَاحِلَتِهِ فَأَقْصَعَتْهُ ـ أَوْ قَالَ فَأَقْعَصَتْهُ ـ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ اغْسِلُوهُ بِمَاءٍ وَسِدْرٍ، وَكَفِّنُوهُ فِي ثَوْبَيْنِ، وَلاَ تُحَنِّطُوهُ وَلاَ تُخَمِّرُوا رَأْسَهُ، فَإِنَّ اللَّهَ يَبْعَثُهُ يَوْمَ الْقِيَامَةِ مُلَبِّيًا ‏"‏‏.‏

2. **Sahih al-Bukhari 1265**  
   - **Narrator:** Ibn `Abbas  
   - **Reference:** Sahih al-Bukhari 1265 | In-book reference: Book 23, Hadith 26 | https://sunnah.com/bukhari:1265  
   - **Source/page:** sahih-bukhari-23-funerals.md, p.1  
   - **English translation:** Narrated Ibn `Abbas:While a man was riding (his Mount) in `Arafat, he fell down from it (his Mount) and broke his neck (and died). The Prophet (ﷺ) said, "Wash him with water and Sidr and shroud him in two pieces of cloth, and neither perfume him, nor cover his head, for he will be resurrected on the Day of Resurrection saying, 'Labbaik,' (i.e. like a pilgrim)
   - **Arabic text:** حَدَّثَنَا أَبُو النُّعْمَانِ، حَدَّثَنَا حَمَّادُ بْنُ زَيْدٍ، عَنْ أَيُّوبَ، عَنْ سَعِيدِ بْنِ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهم ـ قَالَ بَيْنَمَا رَجُلٌ وَاقِفٌ بِعَرَفَةَ إِذْ وَقَعَ عَنْ رَاحِلَتِهِ فَوَقَصَتْهُ ـ أَوْ قَالَ فَأَوْقَصَتْهُ ـ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ اغْسِلُوهُ بِمَاءٍ وَسِدْرٍ، وَكَفِّنُوهُ فِي ثَوْبَيْنِ، وَلاَ تُحَنِّطُوهُ وَلاَ تُخَمِّرُوا رَأْسَهُ، فَإِنَّهُ يُبْعَثُ يَوْمَ الْقِيَامَةِ مُلَبِّيًا ‏"‏‏.‏

3. **Sahih al-Bukhari 1267** - explicitly mentions the man was a **Muhrim**  
   - **Narrator:** Ibn `Abbas  
   - **Reference:** Sahih al-Bukhari 1267 | In-book reference: Book 23, Hadith 28 | https://sunnah.com/bukhari:1267  
   - **Source/page:** sahih-bukhari-23-funerals.md, p.1  
   - **English translation:** Narrated Ibn `Abbas:A man was killed by his camel while we were with the Prophet (ﷺ) and he was a Muhrim. So the Prophet (ﷺ) said, "Wash him with water and Sidr and shroud him in two pieces of cloth and neither perfume him nor cover his head, for Allah will resurrect him on the Day of Resurrection and he will be saying 'Labbaik
   - **Arabic text:** حَدَّثَنَا أَبُو النُّعْمَانِ، أَخْبَرَنَا أَبُو عَوَانَةَ، عَنْ أَبِي بِشْرٍ، عَنْ سَعِيدِ بْنِ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهم ـ أَنَّ رَجُلاً، وَقَصَهُ بَعِيرُهُ، وَنَحْنُ مَعَ النَّبِيِّ صلى الله عليه وسلم وَهْوَ مُحْرِمٌ فَقَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ اغْسِلُوهُ بِمَاءٍ وَسِدْرٍ، وَكَفِّنُوهُ فِي ثَوْبَيْنِ، وَلاَ تُمِسُّوهُ طِيبًا، وَلاَ تُخَمِّرُوا رَأْسَهُ، فَإِنَّ اللَّهَ يَبْعَثُهُ يَوْمَ الْقِيَامَةِ مُلَبِّدًا ‏"‏‏.‏

4. **Sahih al-Bukhari 1849**  
   - **Narrator:** Ibn `Abbas  
   - **Reference:** Sahih al-Bukhari 1849 | In-book reference: Book 28, Hadith 29 | https://sunnah.com/bukhari:1849  
   - **Source/page:** sahih-bukhari-28-penalty-of-hunting.md, p.1  
   - **English translation:** Narrated Ibn `Abbas:While a man was standing with the Prophet (ﷺ) at `Arafat, he fell from his Mount and his neck was crushed by it. The Prophet (ﷺ) said, "Wash the deceased with water and Sidr and shroud him in two pieces of cloth, and neither perfume him nor cover his head, for Allah will resurrect him on the Day of Resurrection and he will be reciting Talbiya
   - **Arabic text:** حَدَّثَنَا سُلَيْمَانُ بْنُ حَرْبٍ، حَدَّثَنَا حَمَّادُ بْنُ زَيْدٍ، عَنْ عَمْرِو بْنِ دِينَارٍ، عَنْ سَعِيدِ بْنِ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ بَيْنَا رَجُلٌ وَاقِفٌ مَعَ النَّبِيِّ صلى الله عليه وسلم بِعَرَفَةَ إِذْ وَقَعَ عَنْ رَاحِلَتِهِ، فَوَقَصَتْهُ ـ أَوْ قَالَ فَأَقْعَصَتْهُ ـ فَقَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ اغْسِلُوهُ بِمَاءٍ وَسِدْرٍ، وَكَفِّنُوهُ فِي ثَوْبَيْنِ ـ أَوْ قَالَ ثَوْبَيْهِ ـ وَلاَ تُحَنِّطُوهُ، وَلاَ تُخَمِّرُوا رَأْسَهُ، فَإِنَّ اللَّهَ يَبْعَثُهُ يَوْمَ الْقِيَامَةِ يُلَبِّي ‏"‏‏.‏

5. **Sahih al-Bukhari 1850**  
   - **Narrator:** Ibn `Abbas  
   - **Reference:** Sahih al-Bukhari 1850 | In-book reference: Book 28, Hadith 30 | https://sunnah.com/bukhari:1850  
   - **Source/page:** sahih-bukhari-28-penalty-of-hunting.md, p.1  
   - **English translation:** Narrated Ibn `Abbas:While a man was standing with the Prophet (ﷺ) at `Arafat, he fell from his Mount and his neck was crushed by it. The Prophet (ﷺ) said, "Wash the deceased with water and Sidr and shroud him in two pieces of cloth, and neither perfume him nor cover his head, for Allah will resurrect him on the Day of Resurrection and he will be reciting Talbiya
   - **Arabic text:** حَدَّثَنَا سُلَيْمَانُ بْنُ حَرْبٍ، حَدَّثَنَا حَمَّادٌ، عَنْ أَيُّوبَ، عَنْ سَعِيدِ بْنِ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ بَيْنَا رَجُلٌ وَاقِفٌ مَعَ النَّبِيِّ صلى الله عليه وسلم بِعَرَفَةَ إِذْ وَقَعَ عَنْ رَاحِلَتِهِ فَوَقَصَتْهُ ـ أَوْ قَالَ فَأَوْقَصَتْهُ ـ فَقَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ اغْسِلُوهُ بِمَاءٍ وَسِدْرٍ، وَكَفِّنُوهُ فِي ثَوْبَيْنِ، وَلاَ تَمَسُّوهُ طِيبًا، وَلاَ تُخَمِّرُوا رَأْسَهُ، وَلاَ تُحَنِّطُوهُ، فَإِنَّ اللَّهَ يَبْعَثُهُ يَوْمَ الْقِيَامَةِ مُلَبِّيًا ‏"‏‏.‏

6. **Sahih al-Bukhari 1851** - explicitly mentions the man was in a state of **Ihram**  
   - **Narrator:** Ibn `Abbas  
   - **Reference:** Sahih al-Bukhari 1851 | In-book reference: Book 28, Hadith 31 | https://sunnah.com/bukhari:1851  
   - **Source/page:** sahih-bukhari-28-penalty-of-hunting.md, p.1  
   - **English translation:** Narrated Ibn `Abbas:A man was in the company of the Prophet (ﷺ) and his she-camel crushed his neck while he was in a state of Ihram and he died Allah's Messenger (ﷺ) said, "Wash him with water and Sidr and shroud him in his two garments; neither perfume him nor cover his head, for he will be resurrected on the Day of Resurrection, reciting Talbiya
   - **Arabic text:** حَدَّثَنَا يَعْقُوبُ بْنُ إِبْرَاهِيمَ، حَدَّثَنَا هُشَيْمٌ، أَخْبَرَنَا أَبُو بِشْرٍ، عَنْ سَعِيدِ بْنِ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ أَنَّ رَجُلاً، كَانَ مَعَ النَّبِيِّ صلى الله عليه وسلم فَوَقَصَتْهُ نَاقَتُهُ، وَهُوَ مُحْرِمٌ، فَمَاتَ، فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ اغْسِلُوهُ بِمَاءٍ وَسِدْرٍ، وَكَفِّنُوهُ فِي ثَوْبَيْهِ، وَلاَ تَمَسُّوهُ بِطِيبٍ، وَلاَ تُخَمِّرُوا رَأْسَهُ، فَإِنَّهُ يُبْعَثُ يَوْمَ الْقِيَامَةِ مُلَبِّيًا ‏"‏‏.‏

7. **Sahih al-Bukhari 1839** - explicitly mentions the man was a **muhrim**  
   - **Narrator:** Ibn `Abbas  
   - **Reference:** Sahih al-Bukhari 1839 | In-book reference: Book 28, Hadith 19 | https://sunnah.com/bukhari:1839  
   - **Source/page:** sahih-bukhari-28-penalty-of-hunting.md, p.1  
   - **English translation:** Narrated Ibn `Abbas:A man was crushed to death by his she-camel and was brought to Allah's Messenger (ﷺ) who said, "Give him a bath and shroud him, but do not cover his head, and do not bring any perfume near to him, as he will be resurrected reciting Talbiya
   - **Arabic text:** حَدَّثَنَا قُتَيْبَةُ، حَدَّثَنَا جَرِيرٌ، عَنْ مَنْصُورٍ، عَنِ الْحَكَمِ، عَنْ سَعِيدِ بْنِ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ وَقَصَتْ بِرَجُلٍ مُحْرِمٍ نَاقَتُهُ، فَقَتَلَتْهُ، فَأُتِيَ بِهِ رَسُولُ اللَّهِ صلى الله عليه وسلم فَقَالَ ‏ "‏ اغْسِلُوهُ، وَكَفِّنُوهُ، وَلاَ تُغَطُّوا رَأْسَهُ، وَلاَ تُقَرِّبُوهُ طِيبًا، فَإِنَّهُ يُبْعَثُ يُهِلُّ ‏"‏‏.‏

</details>

<details>
<summary><strong>Test 8: End boundary (Vowing to walk on foot to the Ka'bah)</strong></summary>

**Query:** What did the Prophet (ﷺ) say about the old man and Uqba bin Amir's sister who vowed to walk on foot to the Ka'bah?

**Agent Response:**

From the retrieved passages, the Prophet (ﷺ) responded differently in the two cases:

## 1. The old man who vowed to walk to the Ka‘bah

**Hadith number and reference:** Sahih al-Bukhari 1865 | In-book reference: Book 28, Hadith 45 | https://sunnah.com/bukhari:1865  
**Narrator:** Narrated Anas:  
**Source page:** sahih-bukhari-28-penalty-of-hunting.md, p.1

### English translation

> Narrated Anas:The Prophet (ﷺ) saw an old man walking, supported by his two sons, and asked about him. The people informed him that he had vowed to go on foot (to the Ka`ba). He said, "Allah is not in need of this old man's torturing himself," and ordered him to ride

### Arabic text

> حَدَّثَنَا ابْنُ سَلاَمٍ، أَخْبَرَنَا الْفَزَارِيُّ، عَنْ حُمَيْدٍ الطَّوِيلِ، قَالَ حَدَّثَنِي ثَابِتٌ، عَنْ أَنَسٍ ـ رضى الله عنه ـ أَنَّ النَّبِيَّ صلى الله عليه وسلم رَأَى شَيْخًا يُهَادَى بَيْنَ ابْنَيْهِ قَالَ ‏"‏ مَا بَالُ هَذَا ‏"‏‏.‏ قَالُوا نَذَرَ أَنْ يَمْشِيَ‏.‏ قَالَ ‏"‏ إِنَّ اللَّهَ عَنْ تَعْذِيبِ هَذَا نَفْسَهُ لَغَنِيٌّ ‏"‏‏.‏ وَأَمَرَهُ أَنْ يَرْكَبَ‏.

### What the Prophet (ﷺ) said

He said:

> "Allah is not in need of this old man's torturing himself"

and he ordered him to ride.

**Citation:** Sahih al-Bukhari 1865 | Book 28, Hadith 45 | sahih-bukhari-28-penalty-of-hunting.md, p.1

---

## 2. `Uqba bin `Amir’s sister who vowed to walk to the Ka‘bah

**Hadith number and reference:** Sahih al-Bukhari 1866 | In-book reference: Book 28, Hadith 46 | https://sunnah.com/bukhari:1866  
**Narrator:** Narrated `Uqba bin 'Amir:  
**Source page:** sahih-bukhari-28-penalty-of-hunting.md, p.1

### English translation

> Narrated `Uqba bin 'Amir:My sister vowed to go on foot to the Ka`ba, and she asked me to take the verdict of the Prophet (ﷺ) about it. So, I did and the Prophet (ﷺ) said, "She should walk and also should ride." Narrated Abul-Khair from `Uqba as above.:

### Arabic text

> حَدَّثَنَا إِبْرَاهِيمُ بْنُ مُوسَى، أَخْبَرَنَا هِشَامُ بْنُ يُوسُفَ، أَنَّ ابْنَ جُرَيْجٍ، أَخْبَرَهُمْ قَالَ أَخْبَرَنِي سَعِيدُ بْنُ أَبِي أَيُّوبَ، أَنَّ يَزِيدَ بْنَ أَبِي حَبِيبٍ، أَخْبَرَهُ أَنَّ أَبَا الْخَيْرِ حَدَّثَهُ عَنْ عُقْبَةَ بْنِ عَامِرٍ، قَالَ نَذَرَتْ أُخْتِي أَنْ تَمْشِيَ، إِلَى بَيْتِ اللَّهِ، وَأَمَرَتْنِي أَنْ أَسْتَفْتِيَ لَهَا النَّبِيَّ صلى الله عليه وسلم فَاسْتَفْتَيْتُهُ، فَقَالَ عَلَيْهِ السَّلاَمُ ‏ "‏ لِتَمْشِ وَلْتَرْكَبْ ‏"‏‏.‏ قَالَ وَكَانَ أَبُو الْخَيْرِ لاَ يُفَارِقُ عُقْبَةَ‏.‏ قَالَ أَبُو عَبْد اللَّهِ حَدَّثَنَا أَبُو عَاصِمٍ عَنْ ابْنِ جُرَيْجٍ عَنْ يَحْيَى بْنِ أَيُّوبَ عَنْ يَزِيدَ عَنْ أَبِي الْخَيْرِ عَنْ عُقْبَةَ فَذَكَرَ الْحَدِيثَ

### What the Prophet (ﷺ) said

He said:

> "She should walk and also should ride."

**Citation:** Sahih al-Bukhari 1866 | Book 28, Hadith 46 | sahih-bukhari-28-penalty-of-hunting.md, p.1

---

## Summary

- For the **old man** who vowed to walk: the Prophet (ﷺ) said, **“Allah is not in need of this old man's torturing himself,”** and **ordered him to ride**.  
  **Citation:** Sahih al-Bukhari 1865 | Book 28, Hadith 45 | sahih-bukhari-28-penalty-of-hunting.md, p.1

- For **`Uqba bin `Amir’s sister** who vowed to walk: the Prophet (ﷺ) said, **“She should walk and also should ride.”**  
  **Citation:** Sahih al-Bukhari 1866 | Book 28, Hadith 46 | sahih-bukhari-28-penalty-of-hunting.md, p.1

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay (Wanita bermusafir tanpa mahram)</strong></summary>

**Query:** Menurut Kitab Jaza' as-Sayd (Book 28) dalam Sahih al-Bukhari, apakah hukum wanita bermusafir tanpa mahram?

**Agent Response:**

Berdasarkan **Kitab Jaza’ as-Sayd (Book 28 - Penalty of Hunting while on Pilgrimage)** dalam Sahih al-Bukhari, hukum wanita bermusafir tanpa mahram ialah **tidak boleh / terlarang**.

## 1) Sahih al-Bukhari 1862

**Narrator:** Narrated Ibn `Abbas  
**Reference:** Sahih al-Bukhari 1862 | In-book reference: Book 28, Hadith 42 | https://sunnah.com/bukhari:1862 | Source file: `(sahih-bukhari-28-penalty-of-hunting.md, p.1)`

**Arabic:**
حَدَّثَنَا أَبُو النُّعْمَانِ، حَدَّثَنَا حَمَّادُ بْنُ زَيْدٍ، عَنْ عَمْرٍو، عَنْ أَبِي مَعْبَدٍ، مَوْلَى ابْنِ عَبَّاسٍ عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏"‏ لاَ تُسَافِرِ الْمَرْأَةُ إِلاَّ مَعَ ذِي مَحْرَمٍ، وَلاَ يَدْخُلُ عَلَيْهَا رَجُلٌ إِلاَّ وَمَعَهَا مَحْرَمٌ ‏"‏‏.‏ فَقَالَ رَجُلٌ يَا رَسُولَ اللَّهِ إِنِّي أُرِيدُ أَنْ أَخْرُجَ فِي جَيْشِ كَذَا وَكَذَا، وَامْرَأَتِي تُرِيدُ الْحَجَّ‏.‏ فَقَالَ ‏"‏ اخْرُجْ مَعَهَا ‏"‏‏.‏

**English translation:**
Narrated Ibn `Abbas:The Prophet (ﷺ) said, "A woman should not travel except with a Dhu-Mahram (her husband or a man with whom that woman cannot marry at all according to the Islamic Jurisprudence), and no man may visit her except in the presence of a Dhu-Mahram." A man got up and said, "O Allah's Messenger (ﷺ)! I intend to go to such and such an army and my wife wants to perform Hajj." The Prophet (ﷺ) said (to him), "Go along with her (to Hajj)

**Hukum yang dinyatakan:**  
Wanita **tidak boleh bermusafir kecuali bersama Dhu-Mahram** (Sahih al-Bukhari 1862, Book 28, Hadith 42, p.1).


---

## 2) Sahih al-Bukhari 1864

**Narrator:** Narrated Qaza'a the slave of Ziyad  
**Reference:** Sahih al-Bukhari 1864 | In-book reference: Book 28, Hadith 44 | https://sunnah.com/bukhari:1864 | Source file: `(sahih-bukhari-28-penalty-of-hunting.md, p.1)`

**Arabic:**
حَدَّثَنَا سُلَيْمَانُ بْنُ حَرْبٍ، حَدَّثَنَا شُعْبَةُ، عَنْ عَبْدِ الْمَلِكِ بْنِ عُمَيْرٍ، عَنْ قَزَعَةَ، مَوْلَى زِيَادٍ قَالَ سَمِعْتُ أَبَا سَعِيدٍ ـ وَقَدْ غَزَا مَعَ النَّبِيِّ صلى الله عليه وسلم ثِنْتَىْ عَشْرَةَ ـ غَزْوَةً ـ قَالَ أَرْبَعٌ سَمِعْتُهُنَّ مِنْ رَسُولِ اللَّهِ صلى الله عليه وسلم أَوْ قَالَ يُحَدِّثُهُنَّ عَنِ النَّبِيِّ صلى الله عليه وسلم ـ فَأَعْجَبْنَنِي وَآنَقْنَنِي ‏ "‏ أَنْ لاَ تُسَافِرَ امْرَأَةٌ مَسِيرَةَ يَوْمَيْنِ لَيْسَ مَعَهَا زَوْجُهَا أَوْ ذُو مَحْرَمٍ، وَلاَ صَوْمَ يَوْمَيْنِ الْفِطْرِ وَالأَضْحَى، وَلاَ صَلاَةَ بَعْدَ صَلاَتَيْنِ بَعْدَ الْعَصْرِ حَتَّى تَغْرُبَ الشَّمْسُ، وَبَعْدَ الصُّبْحِ حَتَّى تَطْلُعَ الشَّمْسُ، وَلاَ تُشَدُّ الرِّحَالُ إِلاَّ إِلَى ثَلاَثَةِ مَسَاجِدَ مَسْجِدِ الْحَرَامِ، وَمَسْجِدِي، وَمَسْجِدِ الأَقْصَى ‏"‏‏.‏

**English translation:**
Narrated Qaza'a the slave of Ziyad:Abu Sa`id who participated in twelve Ghazawat with the Prophet (ﷺ) said, "I heard four things from Allah's Messenger (ﷺ) (or I narrate them from the Prophet (ﷺ) ) which won my admiration and appreciation. They are: -1. "No lady should travel without her husband or without a Dhu-Mahram for a two-days' journey. -2. No fasting is permissible on two days of `Id-ul-Fitr, and `Id-al-Adha. -3. No prayer (may be offered) after two prayers: after the `Asr prayer till the sun set and after the morning prayer till the sun rises. -4. Not to travel (for visiting) except for three mosques: Masjid-al-Haram (in Mecca), my Mosque (in Medina), and Masjid-al-Aqsa (in Jerusalem)

**Hukum yang dinyatakan:**  
Tidak boleh bagi seorang wanita bermusafir selama **perjalanan dua hari** tanpa suaminya atau tanpa **Dhu-Mahram** (Sahih al-Bukhari 1864, Book 28, Hadith 44, p.1).

---

### Kesimpulan menurut Book 28

Menurut **Sahih al-Bukhari 1862** dan **Sahih al-Bukhari 1864** dalam Kitab Jaza’ as-Sayd (Book 28), hukum wanita bermusafir tanpa mahram ialah **terlarang**:  
- Secara umum: wanita tidak boleh bermusafir kecuali dengan **Dhu-Mahram** (Sahih al-Bukhari 1862, Book 28, Hadith 42, p.1).  
- Secara khusus: wanita tidak boleh bermusafir untuk perjalanan **dua hari** tanpa suami atau **Dhu-Mahram** (Sahih al-Bukhari 1864, Book 28, Hadith 44, p.1).

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 29: Virtues of Madinah)</strong></summary>

**Query:** According to the Book of Virtues of Madinah (Book 29), what did the Prophet (ﷺ) say about angels guarding the entrances of Madinah against plague and Ad-Dajjal?

**Agent Response:**

I don't have that in the knowledge base. The retrieved passages only include hadiths from Sahih al-Bukhari Books 8, 9, and 10, and none of them mention the Book of Virtues of Madinah (Book 29) or angels guarding the entrances of Madinah against plague and Ad-Dajjal.

</details>
