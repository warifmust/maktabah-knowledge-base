# QA Report: Sahih al-Bukhari, Book 22 (Forgetfulness in Prayer / Kitab al-Sahw)

- **KB ID:** `sahih-bukhari-22-forgetfulness-in-prayer` (`v1.0.0`)
- **Date Tested:** 2026-12-11
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-22 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `13 / 13` chunks (`13` distinct hadith chunks covering `1224-1236`, `100%` structured metadata coverage)
- **Overall Result:** `8 / 8` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Standing after 2 rak'at of Zuhr) | In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer / Kitab as-Sahw), what did the Prophet do when he stood up after two rakat of Zuhr without sitting for Tashahhud according to Abdullah bin Buhaina? Include Arabic and citation. | Sahih al-Bukhari 1224 / 1225 / 1230 (`'Abdullah bin Buhaina`) | ✅ | ✅ | Retrieved 1225 and 1230 with verbatim Arabic, English, and Sunnah.com URLs |
| 2 | Offering 5 rak'at in Zuhr | In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), what happened when the Prophet offered five rakat in the Zuhr prayer according to Abdullah? | Sahih al-Bukhari 1226 (`'Abdullah`) | ✅ | ✅ | Retrieved 1226 confirming two prostrations of Sahw after Taslim |
| 3 | Dhul-Yadain & finishing after 2 rak'at | In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), what happened when the Prophet finished prayer after two rakat and Dhul-Yadain asked him about it? | Sahih al-Bukhari 1227 / 1228 / 1229 (`Abu Huraira`) | ✅ | ✅ | Retrieved Dhul-Yadain narrations with exact details and citations |
| 4 | Satan confusing rak'at count | In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), what did the Prophet say one should do if Satan confuses him so he does not know how many rakat he prayed according to Abu Huraira? | Sahih al-Bukhari 1231 / 1232 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1231 and 1232 confirming two prostrations while sitting |
| 5 | Gesturing during prayer (Asma & 'Aisha) | In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), what did Asma report about Aisha praying during the eclipse and gesturing with her head? | Sahih al-Bukhari 1235 (`Asma'`) | ✅ | ✅ | Retrieved 1235 with verbatim Arabic and strictly noted text says "a sign" |
| 6 | End boundary (Prophet praying sitting in illness) | In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), what did Aisha report about the Prophet praying while sitting during his illness and gesturing to the people behind him? Include Arabic and citation. | Sahih al-Bukhari 1236 (`'Aisha`) | ✅ | ✅ | Retrieved 1236 with verbatim Arabic, English, narrator, and citation |
| 7 | Cross-lingual Malay (Dhul-Yadain) | Dalam Sahih al-Bukhari Kitab al-Sahw (Book 22), apakah yang berlaku apabila Nabi memberi salam selepas dua rakaat dan ditanya oleh Dzul-Yadain? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1228 (`Abu Huraira`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic, English, and URL |
| 8 | Out-of-scope grounding (Book 23: Funerals) | In Sahih al-Bukhari Book 23 (Funerals / Kitab al-Janaiz), what is the reward for attending a funeral prayer and following it until burial (one Qirat and two Qirats)? | Out of scope (Book 23 not ingested) | ✅ | ✅ | Explicitly stated Book 23 is not in the KB and clearly distinguished Book 2 Hadith 47 |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Standing after 2 rak'at of Zuhr, Hadiths 1225 / 1230)</strong></summary>

**Query:** In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer / Kitab as-Sahw), what did the Prophet do when he stood up after two rakat of Zuhr without sitting for Tashahhud according to Abdullah bin Buhaina? Include Arabic and citation.

**Agent Response:**

In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer / Kitab as-Sahw), Abdullah bin Buhaina reported that the Prophet (ﷺ) stood up after the second rak`a of Zuhr without sitting for the Tashahhud. After completing the prayer, he performed two prostrations while sitting, saying Takbir on each prostration before the Taslim, and then ended the prayer with Taslim; the people also performed the two prostrations with him instead of the sitting he forgot.

### Primary hadith with the fullest details

**Sahih al-Bukhari 1230**  
**Book:** 22 - Forgetfulness in Prayer (كتاب السهو)  
**Narrator:** Narrated `Abdullah bin Buhaina Al-Asdi:  
**Reference:** Sahih al-Bukhari 1230 | In-book reference: Book 22, Hadith 8 | https://sunnah.com/bukhari:1230 | (sahih-bukhari-22-forgetfulness-in-prayer.md, p.1)

**English translation:**
Narrated `Abdullah bin Buhaina Al-Asdi:(the ally of Bani `Abdul Muttalib) Allah's Messenger (ﷺ) stood up for the Zuhr prayer and he should have sat (after the second rak`a but he stood up for the third rak`a without sitting for Tashah-hud) and when he finished the prayer he performed two prostrations and said Takbir on each prostration while sitting, before ending (the prayer) with Taslim; and the people too performed the two prostrations with him instead of the sitting he forgot

**Arabic text:**
حَدَّثَنَا قُتَيْبَةُ بْنُ سَعِيدٍ، حَدَّثَنَا لَيْثٌ، عَنِ ابْنِ شِهَابٍ، عَنِ الأَعْرَجِ، عَنْ عَبْدِ اللَّهِ ابْنِ بُحَيْنَةَ الأَسْدِيِّ، حَلِيفِ بَنِي عَبْدِ الْمُطَّلِبِ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَامَ فِي صَلاَةِ الظُّهْرِ وَعَلَيْهِ جُلُوسٌ، فَلَمَّا أَتَمَّ صَلاَتَهُ سَجَدَ سَجْدَتَيْنِ فَكَبَّرَ فِي كُلِّ سَجْدَةٍ وَهُوَ جَالِسٌ قَبْلَ أَنْ يُسَلِّمَ، وَسَجَدَهُمَا النَّاسُ مَعَهُ مَكَانَ مَا نَسِيَ مِنَ الْجُلُوسِ‏.‏ تَابَعَهُ ابْنُ جُرَيْجٍ عَنِ ابْنِ شِهَابٍ فِي التَّكْبِيرِ‏.‏

---

### Supporting hadith explicitly saying “after two rak`at of Zuhr”

**Sahih al-Bukhari 1225**  
**Book:** 22 - Forgetfulness in Prayer (كتاب السهو)  
**Narrator:** Narrated `Abdullah bin Buhaina:  
**Reference:** Sahih al-Bukhari 1225 | In-book reference: Book 22, Hadith 2 | https://sunnah.com/bukhari:1225 | (sahih-bukhari-22-forgetfulness-in-prayer.md, p.1)

**English translation:**
Narrated `Abdullah bin Buhaina:Allah's Messenger (ﷺ) got up after the second rak`a of the Zuhr prayer without sitting in between (the second and the third rak`at). When he finished the prayer he performed two prostrations (of Sahu) and then finished the prayer with Taslim

**Arabic text:**
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ يَحْيَى بْنِ سَعِيدٍ، عَنْ عَبْدِ الرَّحْمَنِ الأَعْرَجِ، عَنْ عَبْدِ اللَّهِ ابْنِ بُحَيْنَةَ ـ رضى الله عنه ـ أَنَّهُ قَالَ إِنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَامَ مِنِ اثْنَتَيْنِ مِنَ الظُّهْرِ لَمْ يَجْلِسْ بَيْنَهُمَا، فَلَمَّا قَضَى صَلاَتَهُ سَجَدَ سَجْدَتَيْنِ ثُمَّ سَلَّمَ بَعْدَ ذَلِكَ‏.‏

</details>

<details>
<summary><strong>Test 2: Offering 5 rak'at in Zuhr (Hadith 1226)</strong></summary>

**Query:** In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), what happened when the Prophet offered five rakat in the Zuhr prayer according to Abdullah?

**Agent Response:**

According to the narration of ‘Abdullah in Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), when the Prophet ﷺ offered five rak‘at in the Zuhr prayer, someone asked him whether there had been an increase in the prayer. The Prophet ﷺ asked, “What is that?” He was told, “You have offered five rak‘at.” Then the Prophet ﷺ performed two prostrations of Sahu after Taslim.

**Narrator:** Narrated ‘Abdullah  
**Hadith number:** Sahih al-Bukhari 1226  
**Reference:** Sahih al-Bukhari 1226 | In-book reference: Book 22, Hadith 3 | https://sunnah.com/bukhari:1226  
**Source/page:** sahih-bukhari-22-forgetfulness-in-prayer.md, p.1  

**English translation:**  
Narrated ‘Abdullah:  
Once Allah’s Messenger (ﷺ) offered five rak`at in the Zuhr prayer, and somebody asked him whether there was some increase in the prayer. Allah’s Messenger (ﷺ) said, “What is that?” He said, “You have offered five rak`at.” So Allah’s Messenger (ﷺ) performed two prostrations of Sahu after Taslim.

**Exact Arabic text:**  
حَدَّثَنَا أَبُو الْوَلِيدِ، حَدَّثَنَا شُعْبَةُ، عَنِ الْحَكَمِ، عَنْ إِبْرَاهِيمَ، عَنْ عَلْقَمَةَ، عَنْ عَبْدِ اللَّهِ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم صَلَّى الظُّهْرَ خَمْسًا فَقِيلَ لَهُ أَزِيدَ فِي الصَّلاَةِ فَقَالَ ‏"‏ وَمَا ذَاكَ ‏"‏‏.‏ قَالَ صَلَّيْتَ خَمْسًا‏.‏ فَسَجَدَ سَجْدَتَيْنِ بَعْدَ مَا سَلَّمَ‏.

</details>

<details>
<summary><strong>Test 3: Dhul-Yadain & finishing after 2 rak'at (Hadiths 1227 / 1228 / 1229)</strong></summary>

**Query:** In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), what happened when the Prophet finished prayer after two rakat and Dhul-Yadain asked him about it?

**Agent Response:**

In Sahih al-Bukhari Book 22, “Forgetfulness in Prayer” (كتاب السهو), the event is described in the retrieved passages of Hadith 1228 and Hadith 1229, both narrated by Abu Huraira.

---

## 1) Sahih al-Bukhari 1228

- **Narrator:** Narrated Abu Huraira.
- **Reference:** Sahih al-Bukhari 1228 | In-book reference: Book 22, Hadith 5 | https://sunnah.com/bukhari:1228
- **Source/page:** (sahih-bukhari-22-forgetfulness-in-prayer.md, p.1)

### Arabic text
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكُ بْنُ أَنَسٍ، عَنْ أَيُّوبَ بْنِ أَبِي تَمِيمَةَ السَّخْتِيَانِيِّ، عَنْ مُحَمَّدِ بْنِ سِيرِينَ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ‏.‏ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم انْصَرَفَ مِنِ اثْنَتَيْنِ فَقَالَ لَهُ ذُو الْيَدَيْنِ أَقُصِرَتِ الصَّلاَةُ أَمْ نَسِيتَ يَا رَسُولَ اللَّهِ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ أَصَدَقَ ذُو الْيَدَيْنِ ‏"‏‏.‏ فَقَالَ النَّاسُ نَعَمْ‏.‏ فَقَامَ رَسُولُ اللَّهِ صلى الله عليه وسلم فَصَلَّى اثْنَتَيْنِ أُخْرَيَيْنِ ثُمَّ سَلَّمَ ثُمَّ كَبَّرَ فَسَجَدَ مِثْلَ سُجُودِهِ أَوْ أَطْوَلَ ثُمَّ رَفَعَ‏.‏

### English translation
Narrated Abu Huraira.:Once Allah's Messenger (ﷺ) offered two rak`at and finished his prayer. So Dhul-Yadain asked him, "Has the prayer been reduced or have you forgotten?" Allah's Messenger (ﷺ) said, "Has Dhul-Yadain spoken the truth?" The people replied in the affirmative. Then Allah's Messenger (ﷺ) stood up and offered the remaining two rak`at and performed Taslim, and then said Takbir and performed two prostrations like his usual prostrations, or a bit longer, and then got up

### What this passage says happened
According to this passage, when Allah's Messenger (ﷺ) offered two rak`at and finished his prayer, Dhul-Yadain asked whether the prayer had been reduced or whether he had forgotten. The Prophet (ﷺ) then asked the people whether Dhul-Yadain had spoken the truth, and they replied in the affirmative. After that, he stood up, offered the remaining two rak`at, performed Taslim, said Takbir, performed two prostrations like his usual prostrations or a bit longer, and then got up. (Sahih al-Bukhari 1228, p.1)

---

## 2) Sahih al-Bukhari 1229

- **Narrator:** Narrated Abu Huraira
- **Reference:** Sahih al-Bukhari 1229 | In-book reference: Book 22, Hadith 7 | https://sunnah.com/bukhari:1229
- **Source/page:** (sahih-bukhari-22-forgetfulness-in-prayer.md, p.1)

### Arabic text
حَدَّثَنَا حَفْصُ بْنُ عُمَرَ، حَدَّثَنَا يَزِيدُ بْنُ إِبْرَاهِيمَ، عَنْ مُحَمَّدٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ صَلَّى النَّبِيُّ صلى الله عليه وسلم إِحْدَى صَلاَتَىِ الْعَشِيِّ ـ قَالَ مُحَمَّدٌ وَأَكْثَرُ ظَنِّي الْعَصْرَ ـ رَكْعَتَيْنِ ثُمَّ سَلَّمَ ثُمَّ قَامَ إِلَى خَشَبَةٍ فِي مُقَدَّمِ الْمَسْجِدِ فَوَضَعَ يَدَهُ عَلَيْهَا وَفِيهِمْ أَبُو بَكْرٍ وَعُمَرُ ـ رضى الله عنهما ـ فَهَابَا أَنْ يُكَلِّمَاهُ وَخَرَجَ سَرَعَانُ النَّاسِ فَقَالُوا أَقَصُرَتِ الصَّلاَةُ وَرَجُلٌ يَدْعُوهُ النَّبِيُّ صلى الله عليه وسلم ذُو الْيَدَيْنِ فَقَالَ أَنَسِيتَ أَمْ قَصُرَتْ فَقَالَ ‏ "‏ لَمْ أَنْسَ وَلَمْ تُقْصَرْ ‏"‏‏.‏ قَالَ بَلَى قَدْ نَسِيتَ‏.‏ فَصَلَّى رَكْعَتَيْنِ ثُمَّ سَلَّمَ ثُمَّ كَبَّرَ فَسَجَدَ مِثْلَ سُجُودِهِ أَوْ أَطْوَلَ، ثُمَّ رَفَعَ رَأْسَهُ فَكَبَّرَ، ثُمَّ وَضَعَ رَأْسَهُ فَكَبَّرَ فَسَجَدَ مِثْلَ سُجُودِهِ أَوْ أَطْوَلَ، ثُمَّ رَفَعَ رَأْسَهُ وَكَبَّرَ‏.‏

### English translation
Narrated Abu Huraira:The Prophet (ﷺ) offered one of the evening prayers (the sub-narrator Muhammad said, "I think that it was most probably the `Asr prayer") and he finished it after offering two rak`at only. He then stood near a piece of wood in front of the Mosque and put his hand over it. Abu Bakr and `Umar were amongst those who were present, but they dared not talk to him about that (because of excessive respect for him), and those who were in a hurry went out. They said, "Has the prayer been reduced?" A man who was called Dhul-Yadain by the Prophet (ﷺ) said (to the Prophet), "Has the prayer been reduced or have you forgotten?" He said, "Neither have I forgotten, nor has the prayer been reduced." He said, "Certainly you have forgotten." So the Prophet (ﷺ) offered two more rak`at and performed Taslim and then said Takbir and performed a prostration of Sahu like his ordinary prostration or a bit longer and then raised his head and said Takbir and then put his head down and performed a prostration like his ordinary prostration or a bit longer, and then raised his head and said Takbir

### What this passage says happened
According to this passage, the Prophet (ﷺ) offered one of the evening prayers, most probably `Asr, and finished it after only two rak`at. He then stood near a piece of wood in front of the Mosque and put his hand over it. Abu Bakr and `Umar were present, but they dared not talk to him about it because of excessive respect for him. Those who were in a hurry went out and said, "Has the prayer been reduced?" A man called Dhul-Yadain by the Prophet (ﷺ) asked, "Has the prayer been reduced or have you forgotten?" The Prophet (ﷺ) said, "Neither have I forgotten, nor has the prayer been reduced." Dhul-Yadain said, "Certainly you have forgotten." Then the Prophet (ﷺ) offered two more rak`at, performed Taslim, said Takbir, performed a prostration of Sahu like his ordinary prostration or a bit longer, raised his head and said Takbir, put his head down again and performed another prostration like his ordinary prostration or a bit longer, then raised his head and said Takbir. (Sahih al-Bukhari 1229, p.1)

---

## 3) Related note from Book 22: Tashah-hud after the prostrations of Sahu

- **Narrator:** Narrated Salama bin 'Alqama
- **Reference:** Sahih al-Bukhari 1228.2 | In-book reference: Book 22, Hadith 6 | https://sunnah.com/bukhari:1228.2
- **Source/page:** (sahih-bukhari-22-forgetfulness-in-prayer.md, p.1)

### Arabic text
حَدَّثَنَا سُلَيْمَانُ بْنُ حَرْبٍ، حَدَّثَنَا حَمَّادٌ، عَنْ سَلَمَةَ بْنِ عَلْقَمَةَ، قَالَ قُلْتُ لِمُحَمَّدٍ فِي سَجْدَتَىِ السَّهْوِ تَشَهُّدٌ قَالَ لَيْسَ فِي حَدِيثِ أَبِي هُرَيْرَةَ‏.‏

### English translation
Narrated Salama bin 'Alqama:I asked Muhammad (bin Seereen) whether Tashah-hud should be recited after the two prostrations of Sahu. He replied, "It is not (mentioned) in Abu Huraira's narration

### What this passage says
Regarding what happened after the two prostrations of Sahu, this passage states that Salama bin 'Alqama asked Muhammad (bin Seereen) whether Tashah-hud should be recited after the two prostrations of Sahu, and Muhammad replied that it is not mentioned in Abu Huraira's narration. (Sahih al-Bukhari 1228.2, p.1)

---

## Short answer
When the Prophet (ﷺ) finished prayer after two rak`at, Dhul-Yadain asked whether the prayer had been reduced or whether he had forgotten. In one narration, the Prophet (ﷺ) asked the people whether Dhul-Yadain had spoken the truth; they affirmed it, and then he completed the remaining two rak`at, performed Taslim, said Takbir, and performed two prostrations like his usual prostrations or a bit longer. In another narration, he initially said, "Neither have I forgotten, nor has the prayer been reduced," but after Dhul-Yadain insisted that he had forgotten, he offered two more rak`at, performed Taslim, and then performed the prostrations of Sahu. (Sahih al-Bukhari 1228, p.1; Sahih al-Bukhari 1229, p.1)

</details>

<details>
<summary><strong>Test 4: Satan confusing rak'at count (Hadiths 1231 / 1232)</strong></summary>

**Query:** In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), what did the Prophet say one should do if Satan confuses him so he does not know how many rakat he prayed according to Abu Huraira?

**Agent Response:**

According to Abu Huraira in **Sahih al-Bukhari, Book 22 - Forgetfulness in Prayer**, the Prophet ﷺ said that if Satan confuses a person during prayer so that he does not know how many rak‘at he has prayed, then he should **perform two prostrations of Sahu while sitting**.

### Sahih al-Bukhari 1232  
**Book:** 22 - Forgetfulness in Prayer (كتاب السهو)  
**In-book reference:** Book 22, Hadith 10  
**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 1232 | https://sunnah.com/bukhari:1232 | page: p.1  

**English translation:**  
Narrated Abu Huraira:  
Allah’s Messenger (ﷺ) said, “When anyone of you stands for the prayers, Satan comes and puts him in doubts till he forgets how many rak‘at he has prayed. So if this happens to anyone of you, he should perform two prostrations of Sahu while sitting.”

**Arabic text:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنِ ابْنِ شِهَابٍ، عَنْ أَبِي سَلَمَةَ بْنِ عَبْدِ الرَّحْمَنِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ إِنَّ أَحَدَكُمْ إِذَا قَامَ يُصَلِّي جَاءَ الشَّيْطَانُ فَلَبَسَ عَلَيْهِ حَتَّى لاَ يَدْرِيَ كَمْ صَلَّى، فَإِذَا وَجَدَ ذَلِكَ أَحَدُكُمْ فَلْيَسْجُدْ سَجْدَتَيْنِ وَهُوَ جَالِسٌ ‏"‏‏.‏

### Related hadith in the same Book 22  
### Sahih al-Bukhari 1231  
**Book:** 22 - Forgetfulness in Prayer (كتاب السهو)  
**In-book reference:** Book 22, Hadith 9  
**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 1231 | https://sunnah.com/bukhari:1231 | page: p.1  

**English translation:**  
Narrated Abu Huraira:  
Allah’s Messenger (ﷺ) said, “When the call for prayer is made, Satan takes to his heels passing wind so that he may not hear the Adhan and when the call is finished he comes back, and when the Iqama is pronounced, Satan again takes to his heels, and when the Iqama is finished he comes back again and tries to interfere with the person and his thoughts and say, ‘Remember this and that (which he has not thought of before the prayer)’, till the praying person forgets how much he has prayed. If anyone of you does not remember whether he has offered three or four rak‘at then he should perform two prostrations of Sahu while sitting.”

**Arabic text:**  
حَدَّثَنَا مُعَاذُ بْنُ فَضَالَةَ، حَدَّثَنَا هِشَامُ بْنُ أَبِي عَبْدِ اللَّهِ الدَّسْتَوَائِيُّ، عَنْ يَحْيَى بْنِ أَبِي كَثِيرٍ، عَنْ أَبِي سَلَمَةَ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ إِذَا نُودِيَ بِالصَّلاَةِ أَدْبَرَ الشَّيْطَانُ وَلَهُ ضُرَاطٌ حَتَّى لاَ يَسْمَعَ الأَذَانَ، فَإِذَا قُضِيَ الأَذَانُ أَقْبَلَ، فَإِذَا ثُوِّبَ بِهَا أَدْبَرَ فَإِذَا قُضِيَ التَّثْوِيبُ أَقْبَلَ حَتَّى يَخْطِرَ بَيْنَ الْمَرْءِ وَنَفْسِهِ يَقُولُ اذْكُرْ كَذَا وَكَذَا مَا لَمْ يَكُنْ يَذْكُرُ حَتَّى يَظَلَّ الرَّجُلُ إِنْ يَدْرِي كَمْ صَلَّى، فَإِذَا لَمْ يَدْرِ أَحَدُكُمْ كَمْ صَلَّى ثَلاَثًا أَوْ أَرْبَعًا فَلْيَسْجُدْ سَجْدَتَيْنِ وَهْوَ جَالِسٌ ‏"‏‏.

</details>

<details>
<summary><strong>Test 5: Gesturing during prayer (Hadith 1235)</strong></summary>

**Query:** In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), what did Asma report about Aisha praying during the eclipse and gesturing with her head?

**Agent Response:**

According to **Sahih al-Bukhari 1235**, in **Book 22 - Forgetfulness in Prayer (كتاب السهو)**, **Asma’** reported that she went to **Aisha** while Aisha was standing in prayer and the people were also standing. When Asma’ asked what was the matter with the people, Aisha gestured/beckoned with her head toward the sky. When Asma’ asked, “(Is there) a sign?”, Aisha nodded with her head meaning “Yes.”

**English translation:**  
Narrated Asma’:  
“I went to `Aisha and she was standing praying and the people, too, were standing (praying). So I said, ‘What is the matter with the people?’ She beckoned with her head towards the sky. I said, ‘(Is there) a sign?’ She nodded intending to say, ‘Yes’”  
(**Sahih al-Bukhari 1235**; **sahih-bukhari-22-forgetfulness-in-prayer.md, p.1**)

**Exact Arabic text:**  
حَدَّثَنَا يَحْيَى بْنُ سُلَيْمَانَ، قَالَ حَدَّثَنِي ابْنُ وَهْبٍ، حَدَّثَنَا الثَّوْرِيُّ، عَنْ هِشَامٍ، عَنْ فَاطِمَةَ، عَنْ أَسْمَاءَ، قَالَتْ دَخَلْتُ عَلَى عَائِشَةَ ـ رضى الله عنها ـ وَهِيَ تُصَلِّي قَائِمَةً وَالنَّاسُ قِيَامٌ فَقُلْتُ مَا شَأْنُ النَّاسِ فَأَشَارَتْ بِرَأْسِهَا إِلَى السَّمَاءِ‏.‏ فَقُلْتُ آيَةٌ‏.‏ فَقَالَتْ بِرَأْسِهَا أَىْ نَعَمْ‏.  
(**Sahih al-Bukhari 1235**; **sahih-bukhari-22-forgetfulness-in-prayer.md, p.1**)

**Narrator:** Asma’  
**Hadith number:** Sahih al-Bukhari 1235  
**In-book reference:** Book 22, Hadith 13  
**Online reference:** https://sunnah.com/bukhari:1235  
**Source file/page:** sahih-bukhari-22-forgetfulness-in-prayer.md, p.1

**Note:** The Book 22 wording quoted above describes Aisha’s response as a gesture toward the sky and a nod to “a sign”; it does not explicitly use the word “eclipse” in the quoted English translation from this passage.

</details>

<details>
<summary><strong>Test 6: End boundary (Prophet praying sitting in illness, Hadith 1236)</strong></summary>

**Query:** In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer), what did Aisha report about the Prophet praying while sitting during his illness and gesturing to the people behind him? Include Arabic and citation.

**Agent Response:**

In **Sahih al-Bukhari, Book 22 - Forgetfulness in Prayer (كتاب السهو)**, **`Aisha** reported that the Prophet ﷺ prayed sitting during his illness, and when people behind him prayed standing, he gestured/beckoned them to sit. He then said that the imam is to be followed.

**Arabic:**

حَدَّثَنَا إِسْمَاعِيلُ، قَالَ حَدَّثَنِي مَالِكٌ، عَنْ هِشَامٍ، عَنْ أَبِيهِ، عَنْ عَائِشَةَ ـ رضى الله عنها ـ زَوْجِ النَّبِيِّ صلى الله عليه وسلم أَنَّهَا قَالَتْ صَلَّى رَسُولُ اللَّهِ صلى الله عليه وسلم فِي بَيْتِهِ وَهُوَ شَاكٍ جَالِسًا، وَصَلَّى وَرَاءَهُ قَوْمٌ قِيَامًا فَأَشَارَ إِلَيْهِمْ أَنِ اجْلِسُوا فَلَمَّا انْصَرَفَ قَالَ ‏ "‏ إِنَّمَا جُعِلَ الإِمَامُ لِيُؤْتَمَّ بِهِ، فَإِذَا رَكَعَ فَارْكَعُوا وَإِذَا رَفَعَ فَارْفَعُوا ‏"‏‏.‏  
**Source/page:** (sahih-bukhari-22-forgetfulness-in-prayer.md, p.1)

**English translation:**

Narrated `Aisha the wife of the Prophet: Allah's Messenger (ﷺ) during his illness prayed in his house sitting, whereas some people followed him standing, but the Prophet (ﷺ) beckoned them to sit down. On completion of the prayer he said, "The Imam is to be followed. So, bow when he bows, and raise your head when he raises his head."  
**Source/page:** (sahih-bukhari-22-forgetfulness-in-prayer.md, p.1)

**Citation:** Sahih al-Bukhari 1236 | In-book reference: Book 22, Hadith 14 | https://sunnah.com/bukhari:1236 | (sahih-bukhari-22-forgetfulness-in-prayer.md, p.1)

</details>

<details>
<summary><strong>Test 7: Cross-lingual Malay (Dhul-Yadain, Hadith 1228)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab al-Sahw (Book 22), apakah yang berlaku apabila Nabi memberi salam selepas dua rakaat dan ditanya oleh Dzul-Yadain? Sertakan teks Arab dan rujukan.

**Agent Response:**

Dalam Sahih al-Bukhari, **Kitab al-Sahw (Book 22: Forgetfulness in Prayer)**, apabila Nabi ﷺ selesai/mengakhiri solat setelah dua rakaat, Dzul-Yadain bertanya apakah solat itu dipendekkan atau Nabi lupa. Nabi kemudian bertanya kepada para sahabat apakah Dzul-Yadain benar, mereka menjawab “ya”, lalu Nabi berdiri, solat dua rakaat lagi, memberi salam, bertakbir, melakukan dua sujud seperti sujud biasa atau lebih panjang, kemudian bangun.

**Rujukan:**  
Sahih al-Bukhari 1228 | In-book reference: Book 22, Hadith 5 | https://sunnah.com/bukhari:1228  
Sumber dalam knowledge base: sahih-bukhari-22-forgetfulness-in-prayer.md, p.1.

**Narrator:**  
Narrated Abu Huraira.  
**Rujukan:** Sahih al-Bukhari 1228, Book 22, Hadith 5; sahih-bukhari-22-forgetfulness-in-prayer.md, p.1.

**Teks Arab:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكُ بْنُ أَنَسٍ، عَنْ أَيُّوبَ بْنِ أَبِي تَمِيمَةَ السَّخْتِيَانِيِّ، عَنْ مُحَمَّدِ بْنِ سِيرِينَ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ‏.‏ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم انْصَرَفَ مِنِ اثْنَتَيْنِ فَقَالَ لَهُ ذُو الْيَدَيْنِ أَقُصِرَتِ الصَّلاَةُ أَمْ نَسِيتَ يَا رَسُولَ اللَّهِ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ أَصَدَقَ ذُو الْيَدَيْنِ ‏"‏‏.‏ فَقَالَ النَّاسُ نَعَمْ‏.‏ فَقَامَ رَسُولُ اللَّهِ صلى الله عليه وسلم فَصَلَّى اثْنَتَيْنِ أُخْرَيَيْنِ ثُمَّ سَلَّمَ ثُمَّ كَبَّرَ فَسَجَدَ مِثْلَ سُجُودِهِ أَوْ أَطْوَلَ ثُمَّ رَفَعَ‏.‏

**Terjemahan Inggeris:**  
Narrated Abu Huraira.:Once Allah's Messenger (ﷺ) offered two rak`at and finished his prayer. So Dhul-Yadain asked him, "Has the prayer been reduced or have you forgotten?" Allah's Messenger (ﷺ) said, "Has Dhul-Yadain spoken the truth?" The people replied in the affirmative. Then Allah's Messenger (ﷺ) stood up and offered the remaining two rak`at and performed Taslim, and then said Takbir and performed two prostrations like his usual prostrations, or a bit longer, and then got up

**Rujukan untuk teks Arab dan terjemahan:**  
Sahih al-Bukhari 1228, Book 22, Hadith 5; https://sunnah.com/bukhari:1228; sahih-bukhari-22-forgetfulness-in-prayer.md, p.1.

</details>

<details>
<summary><strong>Test 8: Out-of-scope grounding (Book 23: Funerals / Kitab al-Jana'iz)</strong></summary>

**Query:** In Sahih al-Bukhari Book 23 (Funerals / Kitab al-Janaiz), what is the reward for attending a funeral prayer and following it until burial (one Qirat and two Qirats)?

**Agent Response:**

The retrieved knowledge base does not provide a Book 23 (Funerals / Kitab al-Janaiz) passage for this question. The funeral-reward hadith available in the retrieved passages is cited as **Sahih al-Bukhari, Book 2 (Belief), Hadith 47** (Reference: **Sahih al-Bukhari 47**), page/entry **(40)**, source file **sahih-bukhari-02-belief.md**.

**Arabic text:**

حَدَّثَنَا أَحْمَدُ بْنُ عَبْدِ اللَّهِ بْنِ عَلِيٍّ الْمَنْجُوفِيُّ، قَالَ حَدَّثَنَا رَوْحٌ، قَالَ حَدَّثَنَا عَوْفٌ، عَنِ الْحَسَنِ، وَمُحَمَّدٍ، عَنْ أَبِي هُرَيْرَةَ، أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ مَنِ اتَّبَعَ جَنَازَةَ مُسْلِمٍ إِيمَانًا وَاحْتِسَابًا، وَكَانَ مَعَهُ حَتَّى يُصَلَّى عَلَيْهَا، وَيَفْرُغَ مِنْ دَفْنِهَا، فَإِنَّهُ يَرْجِعُ مِنَ الأَجْرِ بِقِيرَاطَيْنِ، كُلُّ قِيرَاطٍ مِثْلُ أُحُدٍ، وَمَنْ صَلَّى عَلَيْهَا ثُمَّ رَجَعَ قَبْلَ أَنْ تُدْفَنَ فَإِنَّهُ يَرْجِعُ بِقِيرَاطٍ ‏"‏‏.‏ تَابَعَهُ عُثْمَانُ الْمُؤَذِّنُ قَالَ حَدَّثَنَا عَوْفٌ عَنْ مُحَمَّدٍ عَنْ أَبِي هُرَيْرَةَ عَنِ النَّبِيِّ صلى الله عليه وسلم نَحْوَهُ‏.‏

**English translation:**

Narrated Abu Huraira: Allah's Messenger (ﷺ) said, "(A believer) who accompanies the funeral procession of a Muslim out of sincere faith and hoping to attain Allah's reward and remains with it till the funeral prayer is offered and the burial ceremonies are over, he will return with a reward of two Qirats. Each Qirat is like the size of the (Mount) Uhud. He who offers the funeral prayer only and returns before the burial, will return with the reward of one Qirat only (sahih-bukhari-02-belief.md)

**Reward stated:**

- **Following the funeral until the prayer is offered and the burial is completed:** the reward is **two Qirats**, and **each Qirat is like the size of Mount Uhud**.  
  Source: Sahih al-Bukhari, Book 2 (Belief), Hadith 47, Reference: Sahih al-Bukhari 47, page/entry (40), file sahih-bukhari-02-belief.md.

- **Offering the funeral prayer only and returning before burial:** the reward is **one Qirat**.  
  Source: Sahih al-Bukhari, Book 2 (Belief), Hadith 47, Reference: Sahih al-Bukhari 47, page/entry (40), file sahih-bukhari-02-belief.md.

</details>
