# QA Report: Sahih al-Bukhari, Book 21 (Actions while Praying / Kitab al-'Amal fi al-Salah)

- **KB ID:** `sahih-bukhari-21-actions-in-prayer` (`v1.0.0`)
- **Date Tested:** 2026-12-11
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-21 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `26 / 26` chunks (`26` distinct hadith chunks covering `1198-1223`, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Ibn 'Abbas at Maimuna's house) | In Sahih al-Bukhari Book 21 (Actions while Praying), what did Kuraib narrate from Ibn Abbas about praying next to the Prophet at Maimuna's house? | Sahih al-Bukhari 1198 (`Kuraib` / `Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1198 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Prohibition of speaking in prayer | In Sahih al-Bukhari Book 21 (Actions while Praying), what did Zaid bin Arqam report about speaking during prayer before the verse 'And stand before Allah with obedience' was revealed? Include Arabic and citation. | Sahih al-Bukhari 1200 (`Zaid bin Arqam`) | ✅ | ✅ | Retrieved 1200 with verbatim Arabic, English, and citation |
| 3 | Subhan Allah for men, clapping for women | In Sahih al-Bukhari Book 21 (Actions while Praying), what did the Prophet say about clapping for women and saying Subhan Allah for men during prayer? Include Arabic and citation. | Sahih al-Bukhari 1203 / 1204 (`Abu Huraira` / `Sahl bin Sa'd`) | ✅ | ✅ | Retrieved 1203 and 1204 with verbatim Arabic and citations |
| 4 | Leveling earth/pebbles during prostration | In Sahih al-Bukhari Book 21 (Actions while Praying), what did the Prophet say about leveling the earth or pebbles during prostration according to Muaiqib? | Sahih al-Bukhari 1207 (`Mu'aiqib`) | ✅ | ✅ | Retrieved 1207 confirming once only if necessary |
| 5 | Prostrating on garment in scorching heat | In Sahih al-Bukhari Book 21 (Actions while Praying), what did the companions do when praying with the Prophet in scorching heat according to Anas bin Malik? | Sahih al-Bukhari 1208 (`Anas bin Malik`) | ✅ | ✅ | Retrieved 1208 with exact narration and citation |
| 6 | Satan interrupting prayer | In Sahih al-Bukhari Book 21 (Actions while Praying), what happened when Satan came in front of the Prophet during prayer according to Abu Huraira? | Sahih al-Bukhari 1210 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1210 with exact narration and Sulaiman's dua |
| 7 | Keeping hands on hips forbidden | In Sahih al-Bukhari Book 21 (Actions while Praying), what is the ruling on keeping one's hands on the hips during prayer according to Abu Huraira? | Sahih al-Bukhari 1219 / 1220 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1219 and 1220 confirming prohibition |
| 8 | Spitting during prayer | In Sahih al-Bukhari Book 21 (Actions while Praying), what did the Prophet say about spitting during prayer because a praying person is speaking in private with his Lord? | Sahih al-Bukhari 1214 (`Anas`) | ✅ | ✅ | Retrieved 1214 with verbatim Arabic, English, and citation |
| 9 | Cross-lingual Malay (Subhan Allah & clapping) | Dalam Sahih al-Bukhari Kitab al-Amal fi al-Salah (Book 21), apakah yang perlu dilakukan oleh lelaki dan wanita jika berlaku sesuatu semasa solat (tasbih dan tepuk tangan)? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1203 / 1204 | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URLs |
| 10 | Out-of-scope grounding (Book 22: Forgetfulness) | In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer / Kitab as-Sahw), what did the Prophet do when he stood up after two rakat of Zuhr without sitting for Tashahhud according to Abdullah bin Buhaina? | Out of scope (Book 22 not yet attached) | ✅ | ✅ | Explicitly stated Book 22 is not in the KB and clearly distinguished Book 10 Hadiths 829-830 |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Ibn 'Abbas at Maimuna's house, Hadith 1198)</strong></summary>

**Query:** In Sahih al-Bukhari Book 21 (Actions while Praying), what did Kuraib narrate from Ibn Abbas about praying next to the Prophet at Maimuna's house?

**Agent Response:**

In Sahih al-Bukhari Book 21 (Actions while Praying), Kuraib narrated from Ibn Abbas that Ibn Abbas spent the night at Maimuna’s house, stood beside the Prophet ﷺ for prayer, and the Prophet ﷺ placed his right hand on Ibn Abbas’s head, twisted his right ear, and then prayed.

**Narrator:** Narrated Kuraib Maula Ibn `Abbas  
**Hadith number:** Sahih al-Bukhari 1198  
**In-book reference:** Book 21, Hadith 1  
**Reference URL:** https://sunnah.com/bukhari:1198  
**Source page:** `sahih-bukhari-21-actions-in-prayer.md`, p.1  

**Arabic text:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ مَخْرَمَةَ بْنِ سُلَيْمَانَ، عَنْ كُرَيْبٍ، مَوْلَى ابْنِ عَبَّاسٍ أَنَّهُ أَخْبَرَهُ عَنْ عَبْدِ اللَّهِ بْنِ عَبَّاسٍ ـ رضى الله عنهما ـ أَنَّهُ بَاتَ عِنْدَ مَيْمُونَةَ أُمِّ الْمُؤْمِنِينَ ـ رضى الله عنها ـ وَهْىَ خَالَتُهُ ـ قَالَ فَاضْطَجَعْتُ عَلَى عَرْضِ الْوِسَادَةِ، وَاضْطَجَعَ رَسُولُ اللَّهِ صلى الله عليه وسلم وَأَهْلُهُ فِي طُولِهَا، فَنَامَ رَسُولُ اللَّهِ صلى الله عليه وسلم حَتَّى انْتَصَفَ اللَّيْلُ أَوْ قَبْلَهُ بِقَلِيلٍ أَوْ بَعْدَهُ بِقَلِيلٍ، ثُمَّ اسْتَيْقَظَ رَسُولُ اللَّهِ صلى الله عليه وسلم فَجَلَسَ، فَمَسَحَ النَّوْمَ عَنْ وَجْهِهِ بِيَدِهِ، ثُمَّ قَرَأَ الْعَشْرَ آيَاتٍ خَوَاتِيمَ سُورَةِ آلِ عِمْرَانَ، ثُمَّ قَامَ إِلَى شَنٍّ مُعَلَّقَةٍ فَتَوَضَّأَ مِنْهَا، فَأَحْسَنَ وُضُوءَهُ، ثُمَّ قَامَ يُصَلِّي‏.‏ قَالَ عَبْدُ اللَّهِ بْنُ عَبَّاسٍ ـ رضى الله عنهما ـ فَقُمْتُ فَصَنَعْتُ مِثْلَ مَا صَنَعَ، ثُمَّ ذَهَبْتُ فَقُمْتُ إِلَى جَنْبِهِ، فَوَضَعَ رَسُولُ اللَّهِ صلى الله عليه وسلم يَدَهُ الْيُمْنَى عَلَى رَأْسِي، وَأَخَذَ بِأُذُنِي الْيُمْنَى يَفْتِلُهَا بِيَدِهِ، فَصَلَّى رَكْعَتَيْنِ، ثُمَّ رَكْعَتَيْنِ، ثُمَّ رَكْعَتَيْنِ، ثُمَّ رَكْعَتَيْنِ، ثُمَّ رَكْعَتَيْنِ، ثُمَّ رَكْعَتَيْنِ، ثُمَّ أَوْتَرَ، ثُمَّ اضْطَجَعَ حَتَّى جَاءَهُ الْمُؤَذِّنُ، فَقَامَ فَصَلَّى رَكْعَتَيْنِ خَفِيفَتَيْنِ، ثُمَّ خَرَجَ فَصَلَّى الصُّبْحَ‏.‏  
**Source:** Sahih al-Bukhari 1198 | Book 21, Hadith 1 | `sahih-bukhari-21-actions-in-prayer.md`, p.1

**English translation:**  
Narrated Kuraib Maula Ibn `Abbas:`Abdullah bin `Abbas said that he had passed a night in the house of Maimuna the mother of the faithful believers , who was his aunt. He said, "I slept across the bed, and Allah's Messenger (ﷺ) along with his wife slept lengthwise. Allah's Messenger (ﷺ) slept till midnight or slightly before or after it. Then Allah's Apostle woke up, sat, and removed the traces of sleep by rubbing his hands over his face. Then he recited the last ten verses of Surat-Al `Imran [2]. Then he went towards a hanging leather watercontainer and performed a perfect ablution and then stood up for prayer." `Abdullah bin `Abbas added, "I got up and did the same as Allah's Messenger (ﷺ) had done and then went and stood by his side. Allah's Messenger (ﷺ) then put his right hand over my head and caught my right ear and twisted it. He offered two rak`at, then two rak`at, then two rak`at, then two rak`at, then two rak`at, then two rak`at and then offered one rak`a witr. Then he lay down till the Mu'adh-dhin came and then he prayed two light rak`at and went out and offered the early morning (Fajr) prayer  
**Source:** Sahih al-Bukhari 1198 | Book 21, Hadith 1 | `sahih-bukhari-21-actions-in-prayer.md`, p.1

</details>

<details>
<summary><strong>Test 2: Prohibition of speaking in prayer (Hadith 1200)</strong></summary>

**Query:** In Sahih al-Bukhari Book 21 (Actions while Praying), what did Zaid bin Arqam report about speaking during prayer before the verse 'And stand before Allah with obedience' was revealed? Include Arabic and citation.

**Agent Response:**

According to the retrieved passage, Zaid bin Arqam reported that during the lifetime of the Prophet (ﷺ) people used to speak during prayer, and one person would tell his companion what he needed, until the verse {حَافِظُوا عَلَى الصَّلَوَاتِ} was revealed; after that they were ordered to remain silent during prayer.

Arabic text:
حَدَّثَنَا إِبْرَاهِيمُ بْنُ مُوسَى، أَخْبَرَنَا عِيسَى ـ هُوَ ابْنُ يُونُسَ ـ عَنْ إِسْمَاعِيلَ، عَنِ الْحَارِثِ بْنِ شُبَيْلٍ، عَنْ أَبِي عَمْرٍو الشَّيْبَانِيِّ، قَالَ قَالَ لِي زَيْدُ بْنُ أَرْقَمَ إِنْ كُنَّا لَنَتَكَلَّمُ فِي الصَّلاَةِ عَلَى عَهْدِ النَّبِيِّ صلى الله عليه وسلم، يُكَلِّمُ أَحَدُنَا صَاحِبَهُ بِحَاجَتِهِ حَتَّى نَزَلَتْ ‏{‏حَافِظُوا عَلَى الصَّلَوَاتِ‏}‏ الآيَةَ، فَأُمِرْنَا بِالسُّكُوتِ‏.‏

Citation: Sahih al-Bukhari 1200, Book 21 (Actions while Praying), In-book reference: Book 21, Hadith 4; source file/page: sahih-bukhari-21-actions-in-prayer.md, p.1.  
Note: The retrieved passage translates the verse as “Guard strictly your prayers (2.238)” and does not include the exact wording “And stand before Allah with obedience.”

</details>

<details>
<summary><strong>Test 3: Subhan Allah for men, clapping for women (Hadiths 1203 / 1204)</strong></summary>

**Query:** In Sahih al-Bukhari Book 21 (Actions while Praying), what did the Prophet say about clapping for women and saying Subhan Allah for men during prayer? Include Arabic and citation.

**Agent Response:**

In **Sahih al-Bukhari, Book 21 - Actions while Praying (كتاب العمل فى الصلاة)**, the Prophet ﷺ said that **saying “Subhan Allah” is for men and clapping is for women** during prayer.

### 1. Sahih al-Bukhari 1203 - Narrated Abu Huraira
**Arabic:**  
حَدَّثَنَا عَلِيُّ بْنُ عَبْدِ اللَّهِ، حَدَّثَنَا سُفْيَانُ، حَدَّثَنَا الزُّهْرِيُّ، عَنْ أَبِي سَلَمَةَ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ التَّسْبِيحُ لِلرِّجَالِ وَالتَّصْفِيقُ لِلنِّسَاءِ ‏"‏‏.‏  

**English translation:**  
Narrated Abu Huraira: The Prophet (ﷺ) said, "The saying 'Subhan Allah' is for men and clapping is for women." (If something happens in the prayer, the men can invite the attention of the Imam by saying "Subhan Allah". And women, by clapping their hands)

**Citation:**  
Sahih al-Bukhari 1203 | In-book reference: Book 21, Hadith 7 | https://sunnah.com/bukhari:1203  
Source file/page: (sahih-bukhari-21-actions-in-prayer.md, p.1)

### 2. Sahih al-Bukhari 1204 - Narrated Sahl bin Sa`d
**Arabic:**  
حَدَّثَنَا يَحْيَى، أَخْبَرَنَا وَكِيعٌ، عَنْ سُفْيَانَ، عَنْ أَبِي حَازِمٍ، عَنْ سَهْلِ بْنِ سَعْدٍ ـ رضى الله عنه ـ قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ التَّسْبِيحُ لِلرِّجَالِ وَالتَّصْفِيحُ لِلنِّسَاءِ ‏"‏‏.‏  

**English translation:**  
Narrated Sahl bin Sa`d: The Prophet (ﷺ) said, "The saying 'Subhan Allah' is for men and clapping is for women"

**Citation:**  
Sahih al-Bukhari 1204 | In-book reference: Book 21, Hadith 8 | https://sunnah.com/bukhari:1204  
Source file/page: (sahih-bukhari-21-actions-in-prayer.md, p.1)

</details>

<details>
<summary><strong>Test 4: Leveling earth/pebbles during prostration (Hadith 1207)</strong></summary>

**Query:** In Sahih al-Bukhari Book 21 (Actions while Praying), what did the Prophet say about leveling the earth or pebbles during prostration according to Muaiqib?

**Agent Response:**

According to the retrieved passage, **Mu’aiqib** narrated that the Prophet (ﷺ) spoke about a man **leveling the earth where he prostrates** and said:

**Arabic:**

حَدَّثَنَا أَبُو نُعَيْمٍ، حَدَّثَنَا شَيْبَانُ، عَنْ يَحْيَى، عَنْ أَبِي سَلَمَةَ، قَالَ حَدَّثَنِي مُعَيْقِيبٌ، أَنَّ النَّبِيَّ صلى الله عليه وسلم قَالَ فِي الرَّجُلِ يُسَوِّي التُّرَابَ حَيْثُ يَسْجُدُ قَالَ ‏ "‏ إِنْ كُنْتَ فَاعِلاً فَوَاحِدَةً ‏"‏‏.‏  
(sahih-bukhari-21-actions-in-prayer.md, p.1)

**English translation:**

Narrated Mu’aiqib:  
The Prophet (ﷺ) talked about a man leveling the earth on prostrating, and said, "If you have to do so, then do it once"  
(sahih-bukhari-21-actions-in-prayer.md, p.1)

**Hadith number / reference:**  
Sahih al-Bukhari **1207** | In-book reference: Book 21, Hadith 11 | https://sunnah.com/bukhari:1207  
(sahih-bukhari-21-actions-in-prayer.md, p.1)

So, according to Mu’aiqib, the Prophet’s instruction was: **if you must level the earth during prostration, do it only once**. The retrieved passage mentions **earth** and does **not** mention pebbles (sahih-bukhari-21-actions-in-prayer.md, p.1).

</details>

<details>
<summary><strong>Test 5: Prostrating on garment in scorching heat (Hadith 1208)</strong></summary>

**Query:** In Sahih al-Bukhari Book 21 (Actions while Praying), what did the companions do when praying with the Prophet in scorching heat according to Anas bin Malik?

**Agent Response:**

According to **Sahih al-Bukhari Book 21 (Actions while Praying), Hadith 1208**, narrated by **Anas bin Malik**, the companions would do the following when praying with the Prophet ﷺ in scorching heat:

> If someone could not put his face on the earth because of the heat, he would **spread his clothes and prostrate over them**.

**Arabic text:**

حَدَّثَنَا مُسَدَّدٌ، حَدَّثَنَا بِشْرٌ، حَدَّثَنَا غَالِبٌ، عَنْ بَكْرِ بْنِ عَبْدِ اللَّهِ، عَنْ أَنَسِ بْنِ مَالِكٍ ـ رضى الله عنه ـ قَالَ كُنَّا نُصَلِّي مَعَ النَّبِيِّ صلى الله عليه وسلم فِي شِدَّةِ الْحَرِّ، فَإِذَا لَمْ يَسْتَطِعْ أَحَدُنَا أَنْ يُمَكِّنَ وَجْهَهُ مِنَ الأَرْضِ بَسَطَ ثَوْبَهُ فَسَجَدَ عَلَيْهِ‏.‏

**English translation:**

Narrated Anas bin Malik:

We used to pray with the Prophet (ﷺ) in scorching heat, and if someone of us could not put his face on the earth (because of the heat) then he would spread his clothes and prostrate over them.

**Narrator:** Anas bin Malik  
**Hadith number:** Sahih al-Bukhari 1208  
**In-book reference:** Book 21, Hadith 12  
**Reference:** https://sunnah.com/bukhari:1208  
**Source:** sahih-bukhari-21-actions-in-prayer.md, p.1

</details>

<details>
<summary><strong>Test 6: Satan interrupting prayer (Hadith 1210)</strong></summary>

**Query:** In Sahih al-Bukhari Book 21 (Actions while Praying), what happened when Satan came in front of the Prophet during prayer according to Abu Huraira?

**Agent Response:**

According to Abu Huraira, when Satan came in front of the Prophet during prayer, the Prophet said that Satan tried to interrupt his prayer, but Allah gave him an upper hand over Satan, he choked him, he thought of tying Satan to a pillar of the mosque until people could see him in the morning, then he remembered Solomon’s statement, “My Lord! Bestow on me a kingdom such as shall not belong to any other after me,” and Allah returned Satan with his head down, humiliated.

**Narrator:** Abu Huraira  
**Hadith number/reference:** Sahih al-Bukhari 1210 | In-book reference: Book 21, Hadith 14 | https://sunnah.com/bukhari:1210  
**Source/page:** (sahih-bukhari-21-actions-in-prayer.md, p.1)

**Arabic text:**  
حَدَّثَنَا مَحْمُودٌ، حَدَّثَنَا شَبَابَةُ، حَدَّثَنَا شُعْبَةُ، عَنْ مُحَمَّدِ بْنِ زِيَادٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم أَنَّهُ صَلَّى صَلاَةً قَالَ "إِنَّ الشَّيْطَانَ عَرَضَ لِي، فَشَدَّ عَلَىَّ لِيَقْطَعَ الصَّلاَةَ عَلَىَّ، فَأَمْكَنَنِي اللَّهُ مِنْهُ، فَذَعَتُّهُ، وَلَقَدْ هَمَمْتُ أَنْ أُوثِقَهُ إِلَى سَارِيَةٍ حَتَّى تُصْبِحُوا فَتَنْظُرُوا إِلَيْهِ فَذَكَرْتُ قَوْلَ سُلَيْمَانَ ـ عَلَيْهِ السَّلاَمُ ـ رَبِّ هَبْ لِي مُلْكًا لاَ يَنْبَغِي لأَحَدٍ مِنْ بَعْدِي. فَرَدَّهُ اللَّهُ خَاسِيًا". ثُمَّ قَالَ النَّضْرُ بْنُ شُمَيْلٍ فَذَعَتُّهُ بِالذَّالِ أَىْ خَنَقْتُهُ وَفَدَعَّتُّهُ مِنْ قَوْلِ اللَّهِ {يَوْمَ يُدَعُّونَ} أَىْ يُدْفَعُونَ وَالصَّوَابُ، فَدَعَتُّهُ إِلاَّ أَنَّهُ كَذَا قَالَ بِتَشْدِيدِ الْعَيْنِ وَالتَّاءِ.  
**Source/page:** (sahih-bukhari-21-actions-in-prayer.md, p.1)

**English translation:**  
Narrated Abu Huraira:The Prophet (ﷺ) once offered the prayer and said, "Satan came in front of me and tried to interrupt my prayer, but Allah gave me an upper hand on him and I choked him. No doubt, I thought of tying him to one of the pillars of the mosque till you get up in the morning and see him. Then I remembered the statement of Prophet Solomon, 'My Lord ! Bestow on me a kingdom such as shall not belong to any other after me.' Then Allah made him (Satan) return with his head down (humiliated)  
**Source/page:** (sahih-bukhari-21-actions-in-prayer.md, p.1)

</details>

<details>
<summary><strong>Test 7: Keeping hands on hips forbidden (Hadiths 1219 / 1220)</strong></summary>

**Query:** In Sahih al-Bukhari Book 21 (Actions while Praying), what is the ruling on keeping one's hands on the hips during prayer according to Abu Huraira?

**Agent Response:**

According to Abu Huraira in **Sahih al-Bukhari Book 21 (Actions while Praying)**, keeping the hands on the hips during prayer is **forbidden**.

### 1. Sahih al-Bukhari 1219
- **Narrator:** Abu Huraira  
- **English translation:** “Narrated Abu Huraira:It was forbidden to keep the hands on the hips during the prayer. (This is narrated by Abu Huraira from the Prophet)”  
- **Arabic text:**  
  ```text
  حَدَّثَنَا أَبُو النُّعْمَانِ، حَدَّثَنَا حَمَّادٌ، عَنْ أَيُّوبَ، عَنْ مُحَمَّدٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ نُهِيَ عَنِ الْخَصْرِ، فِي الصَّلاَةِ‏.‏ وَقَالَ هِشَامٌ وَأَبُو هِلاَلٍ عَنِ ابْنِ سِيرِينَ، عَنْ أَبِي هُرَيْرَةَ، عَنِ النَّبِيِّ صلى الله عليه وسلم‏.‏
  ```
- **Reference:** Sahih al-Bukhari 1219 | In-book reference: Book 21, Hadith 23 | https://sunnah.com/bukhari:1219  
- **Source:** (sahih-bukhari-21-actions-in-prayer.md, p.1)

### 2. Sahih al-Bukhari 1220
- **Narrator:** Abu Huraira  
- **English translation:** “Narrated Abu Huraira:It was forbidden to pray with the hands over one's hips”  
- **Arabic text:**  
  ```text
  حَدَّثَنَا عَمْرُو بْنُ عَلِيٍّ، حَدَّثَنَا يَحْيَى، حَدَّثَنَا هِشَامٌ، حَدَّثَنَا مُحَمَّدٌ، عَنْ أَبِي هُرَيْرَةَ، رضى الله عنه قَالَ نُهِيَ أَنْ يُصَلِّيَ الرَّجُلُ مُخْتَصِرًا‏.‏
  ```
- **Reference:** Sahih al-Bukhari 1220 | In-book reference: Book 21, Hadith 24 | https://sunnah.com/bukhari:1220  
- **Source:** (sahih-bukhari-21-actions-in-prayer.md, p.1)

**Ruling:** Placing the hands on the hips during prayer is prohibited, as stated in both hadiths (source: sahih-bukhari-21-actions-in-prayer.md, p.1).

</details>

<details>
<summary><strong>Test 8: Spitting during prayer (Hadith 1214)</strong></summary>

**Query:** In Sahih al-Bukhari Book 21 (Actions while Praying), what did the Prophet say about spitting during prayer because a praying person is speaking in private with his Lord?

**Agent Response:**

In Sahih al-Bukhari Book 21 (Actions while Praying), the Prophet said:

**Arabic:**  
حَدَّثَنَا مُحَمَّدٌ، حَدَّثَنَا غُنْدَرٌ، حَدَّثَنَا شُعْبَةُ، قَالَ سَمِعْتُ قَتَادَةَ، عَنْ أَنَسٍ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ إِذَا كَانَ فِي الصَّلاَةِ فَإِنَّهُ يُنَاجِي رَبَّهُ، فَلاَ يَبْزُقَنَّ بَيْنَ يَدَيْهِ وَلاَ عَنْ يَمِينِهِ، وَلَكِنْ عَنْ شِمَالِهِ تَحْتَ قَدَمِهِ الْيُسْرَى ‏"‏‏.‏  

**English translation:**  
Narrated Anas: The Prophet (ﷺ) said, "Whenever anyone of you is in prayer, he is speaking in private to his Lord and so he should neither spit in front of him nor on his right side but to his left side under his left foot."

**Narrator:** Anas  
**Hadith number:** Sahih al-Bukhari 1214  
**Reference:** Sahih al-Bukhari 1214 | In-book reference: Book 21, Hadith 18 | https://sunnah.com/bukhari:1214  
**Source page:** (sahih-bukhari-21-actions-in-prayer.md, p.1)

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay (Subhan Allah & clapping, Hadiths 1203 / 1204)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab al-Amal fi al-Salah (Book 21), apakah yang perlu dilakukan oleh lelaki dan wanita jika berlaku sesuatu semasa solat (tasbih dan tepuk tangan)? Sertakan teks Arab dan rujukan.

**Agent Response:**

Berdasarkan **Sahih al-Bukhari, Kitab 21 - Actions while Praying (كتاب العمل فى الصلاة)**, jika terjadi sesuatu semasa solat, **lelaki mengucapkan “Subhan Allah” (tasbih)**, manakala **wanita bertepuk tangan**. Ini dirujuk dalam dua hadis berikut:

---

## 1. Sahih al-Bukhari 1203

**Narrator:** Narrated Abu Huraira  
**Book:** 21 - Actions while Praying (كتاب العمل فى الصلاة)  
**In-book reference:** Book 21, Hadith 7  
**Reference:** Sahih al-Bukhari 1203 | https://sunnah.com/bukhari:1203  
**Source file/page:** `sahih-bukhari-21-actions-in-prayer.md, p.1`

### Teks Arab
> حَدَّثَنَا عَلِيُّ بْنُ عَبْدِ اللَّهِ، حَدَّثَنَا سُفْيَانُ، حَدَّثَنَا الزُّهْرِيُّ، عَنْ أَبِي سَلَمَةَ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ التَّسْبِيحُ لِلرِّجَالِ وَالتَّصْفِيقُ لِلنِّسَاءِ ‏"‏‏.‏

### Terjemahan English
> Narrated Abu Huraira:The Prophet (ﷺ) said, "The saying 'Subhan Allah' is for men and clapping is for women." (If something happens in the prayer, the men can invite the attention of the Imam by saying "Subhan Allah". And women, by clapping their hands)

**Kesimpulan dari hadis ini:**  
Jika sesuatu berlaku semasa solat, lelaki memberi isyarat dengan mengucapkan **“Subhan Allah”** untuk mengundang perhatian imam, manakala wanita memberi isyarat dengan **bertepuk tangan**  
*(Sahih al-Bukhari 1203, Book 21, Hadith 7, `sahih-bukhari-21-actions-in-prayer.md, p.1`)*.

---

## 2. Sahih al-Bukhari 1204

**Narrator:** Narrated Sahl bin Sa`d  
**Book:** 21 - Actions while Praying (كتاب العمل فى الصلاة)  
**In-book reference:** Book 21, Hadith 8  
**Reference:** Sahih al-Bukhari 1204 | https://sunnah.com/bukhari:1204  
**Source file/page:** `sahih-bukhari-21-actions-in-prayer.md, p.1`

### Teks Arab
> حَدَّثَنَا يَحْيَى، أَخْبَرَنَا وَكِيعٌ، عَنْ سُفْيَانَ، عَنْ أَبِي حَازِمٍ، عَنْ سَهْلِ بْنِ سَعْدٍ ـ رضى الله عنه ـ قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ التَّسْبِيحُ لِلرِّجَالِ وَالتَّصْفِيقُ لِلنِّسَاءِ ‏"‏‏.‏

### Terjemahan English
> Narrated Sahl bin Sa`d:The Prophet (ﷺ) said, "The saying 'Subhan Allah' is for men and clapping is for women"

**Kesimpulan dari hadis ini:**  
Nabi ﷺ menyatakan bahawa **tasbih/“Subhan Allah” adalah untuk lelaki**, dan **tepuk tangan adalah untuk wanita**  
*(Sahih al-Bukhari 1204, Book 21, Hadith 8, `sahih-bukhari-21-actions-in-prayer.md, p.1`)*.

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 22: Forgetfulness in Prayer)</strong></summary>

**Query:** In Sahih al-Bukhari Book 22 (Forgetfulness in Prayer / Kitab as-Sahw), what did the Prophet do when he stood up after two rakat of Zuhr without sitting for Tashahhud according to Abdullah bin Buhaina?

**Agent Response:**

The retrieved passages do not include a Book 22 / *Kitab as-Sahw* citation. The report of Abdullah bin Buhaina is available in the knowledge base under **Sahih al-Bukhari, Book 10: Call to Prayers (*Kitab al-Adhan*)**.

According to the retrieved hadiths, when the Prophet ﷺ led the Zuhr prayer and stood up after the first two rak‘ahs without sitting for the Tashahhud, the people stood with him. At the end of the prayer, while the people were waiting for the Taslim, he said the Takbir while sitting, performed two prostrations before the Taslim, and then said the Taslim.

### Sahih al-Bukhari 829  
**Reference:** Sahih al-Bukhari, Book 10: Call to Prayers (*Kitab al-Adhan*), Hadith 829  
**Source/page:** *sahih-bukhari-10-adhan.md*, Book 10, page 225  
**Narrator:** Abdullah bin Buhaina  

**Arabic:**  
حَدَّثَنَا أَبُو الْيَمَانِ، قَالَ أَخْبَرَنَا شُعَيْبٌ، عَنِ الزُّهْرِيِّ، قَالَ حَدَّثَنِي عَبْدُ الرَّحْمَنِ بْنُ هُرْمُزَ، مَوْلَى بَنِي عَبْدِ الْمُطَّلِبِ ـ وَقَالَ مَرَّةً مَوْلَى رَبِيعَةَ بْنِ الْحَارِثِ ـ أَنَّ عَبْدَ اللَّهِ ابْنَ بُحَيْنَةَ ـ وَهْوَ مِنْ أَزْدِ شَنُوءَةَ وَهْوَ حَلِيفٌ لِبَنِي عَبْدِ مَنَافٍ، وَكَانَ مِنْ أَصْحَابِ النَّبِيِّ صلى الله عليه وسلم‏.‏ أَنَّ النَّبِيَّ صلى الله عليه وسلم صَلَّى بِهِمُ الظُّهْرَ فَقَامَ فِي الرَّكْعَتَيْنِ الأُولَيَيْنِ لَمْ يَجْلِسْ، فَقَامَ النَّاسُ مَعَهُ حَتَّى إِذَا قَضَى الصَّلاَةَ، وَانْتَظَرَ النَّاسُ تَسْلِيمَهُ، كَبَّرَ وَهْوَ جَالِسٌ، فَسَجَدَ سَجْدَتَيْنِ قَبْلَ أَنْ يُسَلِّمَ ثُمَّ سَلَّمَ‏.‏

**English:**  
Narrated `Abdullah bin Buhaina:(he was from the tribe of Uzd Shanu'a [??] and was the ally of the tribe of `Abdul-Manaf and was one of the companions of the Prophet): Once the Prophet (ﷺ) led us in the Zuhr prayer and stood up after the second rak`a and did not sit down. The people stood up with him. When the prayer was about to end and the people were waiting for him to say the Taslim, he said Takbir while sitting and prostrated twice before saying the Taslim and then he said the Taslim.

### Sahih al-Bukhari 830  
**Reference:** Sahih al-Bukhari, Book 10: Call to Prayers (*Kitab al-Adhan*), Hadith 830  
**Source/page:** *sahih-bukhari-10-adhan.md*, Book 10, page 226  
**Narrator:** Abdullah bin Malik bin Buhaina  

**Arabic:**  
حَدَّثَنَا قُتَيْبَةُ بْنُ سَعِيدٍ، قَالَ حَدَّثَنَا بَكْرٌ، عَنْ جَعْفَرِ بْنِ رَبِيعَةَ، عَنِ الأَعْرَجِ، عَنْ عَبْدِ اللَّهِ بْنِ مَالِكٍ ابْنِ بُحَيْنَةَ، قَالَ صَلَّى بِنَا رَسُولُ اللَّهِ صلى الله عليه وسلم الظُّهْرَ فَقَامَ وَعَلَيْهِ جُلُوسٌ، فَلَمَّا كَانَ فِي آخِرِ صَلاَتِهِ سَجَدَ سَجْدَتَيْنِ وَهْوَ جَالِسٌ‏.‏

**English:**  
Narrated `Abdullah bin Malik bin Buhaina:Once Allah's Messenger (ﷺ) led us in the Zuhr prayer and got up (after the prostrations of the second rak`a) although he should have sat (for the Tashahhud). So at the end of the prayer, he prostrated twice while sitting (prostrations of Sahu).

</details>
