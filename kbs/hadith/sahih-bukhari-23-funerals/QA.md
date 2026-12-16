# QA Report: Sahih al-Bukhari, Book 23 (Funerals / Kitab al-Jana'iz)

- **KB ID:** `sahih-bukhari-23-funerals` (`v1.0.0`)
- **Date Tested:** 2026-12-16
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-23 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `148 / 148` chunks (`146` distinct hadith numbers covering `1237-1394`, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Dying without Shirk enters Paradise) | In Sahih al-Bukhari Book 23 (Funerals), what glad tidings did Abu Dhar narrate about whoever dies without associating anything with Allah? Include Arabic and citation. | Sahih al-Bukhari 1237 (`Abu Dhar`) | ✅ | ✅ | Retrieved 1237 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Patience at the first stroke of calamity | In Sahih al-Bukhari Book 23 (Funerals), what did the Prophet say to the woman weeping beside a grave about when real patience is shown? | Sahih al-Bukhari 1283 (`Anas bin Malik`) | ✅ | ✅ | Retrieved 1283 with verbatim Arabic, English, and citation |
| 3 | Standing for a Jewish funeral procession | In Sahih al-Bukhari Book 23 (Funerals), what did the Prophet say when he stood up for a passing funeral procession and was told it was the funeral of a Jew? | Sahih al-Bukhari 1311 / 1313 | ✅ | ✅ | Retrieved 1311 and 1313 ("Was it not a soul?") with citations |
| 4 | Reward of one Qirat and two Qirats | In Sahih al-Bukhari Book 23 (Funerals / Kitab al-Janaiz), what is the reward for attending a funeral prayer and following it until burial (one Qirat and two Qirats)? Include Arabic and citation. | Sahih al-Bukhari 1324 / 1325 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1325 with verbatim Arabic, English, and Sunnah.com URL |
| 5 | Punishment in the two graves | In Sahih al-Bukhari Book 23 (Funerals), why were the two people in the two graves being punished when the Prophet passed by them according to Ibn Abbas? | Sahih al-Bukhari 1361 / 1378 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1361 and 1378 (urine and calumny/backbiting) with citations |
| 6 | Every child born on Fitra | In Sahih al-Bukhari Book 23 (Funerals), what did Abu Huraira narrate about every child being born on Fitra? | Sahih al-Bukhari 1358 / 1359 / 1385 (`Abu Huraira`) | ✅ | ✅ | Retrieved Fitra narrations with exact details and citations |
| 7 | End boundary (Do not abuse the dead) | In Sahih al-Bukhari Book 23 (Funerals), what did the Prophet say about abusing the dead according to Aisha? Include Arabic and citation. | Sahih al-Bukhari 1393 (`'Aisha`) | ✅ | ✅ | Retrieved 1393 with verbatim Arabic, English, narrator, and URL |
| 8 | Cross-lingual Malay (Patience at first stroke) | Dalam Sahih al-Bukhari Kitab al-Janaiz (Book 23), bilakah kesabaran yang sebenar menurut sabda Nabi kepada wanita yang menangis di tepi kubur? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1283 (`Anas bin Malik`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URL |
| 9 | Cross-lingual Malay (One and two Qirats) | Dalam Sahih al-Bukhari Book 23, apakah ganjaran mengiringi jenazah sehingga disolatkan dan dikebumikan (satu qirat dan dua qirat)? Sertakan rujukan. | Sahih al-Bukhari 1324 / 1325 | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic, English, and citations |
| 10 | Out-of-scope grounding (Book 24: Zakat) | In Sahih al-Bukhari Book 24 (Obligatory Charity Tax / Zakat), what did the Prophet instruct Muadh bin Jabal when sending him to Yemen regarding Zakat? | Out of scope (Book 24 not yet attached) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Dying without Shirk enters Paradise, Hadith 1237)</strong></summary>

**Query:** In Sahih al-Bukhari Book 23 (Funerals), what glad tidings did Abu Dhar narrate about whoever dies without associating anything with Allah? Include Arabic and citation.

**Agent Response:**

In Sahih al-Bukhari, Book 23 (Funerals / Al-Janaa’iz), Abu Dhar narrated that the Prophet ﷺ received glad tidings from his Lord that whoever dies among the followers of Islam without associating anything with Allah will enter Paradise-even if he committed illegal sexual intercourse (adultery) and theft.

**Arabic text:**

حَدَّثَنَا مُوسَى بْنُ إِسْمَاعِيلَ، حَدَّثَنَا مَهْدِيُّ بْنُ مَيْمُونٍ، حَدَّثَنَا وَاصِلٌ الأَحْدَبُ، عَنِ الْمَعْرُورِ بْنِ سُوَيْدٍ، عَنْ أَبِي ذَرٍّ ـ رضى الله عنه ـ قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏"‏ أَتَانِي آتٍ مِنْ رَبِّي فَأَخْبَرَنِي ـ أَوْ قَالَ بَشَّرَنِي ـ أَنَّهُ مَنْ مَاتَ مِنْ أُمَّتِي لاَ يُشْرِكُ بِاللَّهِ شَيْئًا دَخَلَ الْجَنَّةَ ‏"‏‏.‏ قُلْتُ وَإِنْ زَنَى وَإِنْ سَرَقَ قَالَ ‏"‏ وَإِنْ زَنَى وَإِنْ سَرَقَ ‏"‏‏.‏

**English translation:**

Narrated Abu Dhar: Allah's Messenger (ﷺ) said, "Someone came to me from my Lord and gave me the news (or good tidings) that if any of my followers dies worshipping none (in any way) along with Allah, he will enter Paradise." I asked, "Even if he committed illegal sexual intercourse (adultery) and theft?" He replied, "Even if he committed illegal sexual intercourse (adultery) and theft".

**Citation:** Sahih al-Bukhari 1237 | In-book reference: Book 23, Hadith 1 | https://sunnah.com/bukhari:1237 | (sahih-bukhari-23-funerals.md, p.1)

</details>

<details>
<summary><strong>Test 2: Patience at the first stroke of calamity (Hadith 1283)</strong></summary>

**Query:** In Sahih al-Bukhari Book 23 (Funerals), what did the Prophet say to the woman weeping beside a grave about when real patience is shown?

**Agent Response:**

In Sahih al-Bukhari Book 23 (Funerals), the Prophet (ﷺ) told the woman weeping beside a grave that patience is shown at the first stroke of a calamity.

- **English translation:** “Verily, the patience is at the first stroke of a calamity”  
  (Sahih al-Bukhari 1283 | Book 23, Hadith 43 | https://sunnah.com/bukhari:1283 | sahih-bukhari-23-funerals.md, p.1)

- **Arabic text:**  
  فَقَالَ ‏"‏ إِنَّمَا الصَّبْرُ عِنْدَ الصَّدْمَةِ الأُولَى ‏"‏  
  (Sahih al-Bukhari 1283 | Book 23, Hadith 43 | https://sunnah.com/bukhari:1283 | sahih-bukhari-23-funerals.md, p.1)

- **Full relevant Arabic from the retrieved passage:**  
  حَدَّثَنَا آدَمُ، حَدَّثَنَا شُعْبَةُ، حَدَّثَنَا ثَابِتٌ، عَنْ أَنَسِ بْنِ مَالِكٍ ـ رضى الله عنه ـ قَالَ مَرَّ النَّبِيُّ صلى الله عليه وسلم بِامْرَأَةٍ تَبْكِي عِنْدَ قَبْرٍ فَقَالَ ‏"‏ اتَّقِي اللَّهَ وَاصْبِرِي ‏"‏‏.‏ قَالَتْ إِلَيْكَ عَنِّي، فَإِنَّكَ لَمْ تُصَبْ بِمُصِيبَتِي، وَلَمْ تَعْرِفْهُ‏.‏ فَقِيلَ لَهَا إِنَّهُ النَّبِيُّ صلى الله عليه وسلم‏.‏ فَأَتَتْ باب النَّبِيِّ صلى الله عليه وسلم فَلَمْ تَجِدْ عِنْدَهُ بَوَّابِينَ فَقَالَتْ لَمْ أَعْرِفْكَ‏.‏ فَقَالَ ‏"‏ إِنَّمَا الصَّبْرُ عِنْدَ الصَّدْمَةِ الأُولَى ‏"‏‏.‏  
  (Sahih al-Bukhari 1283 | Book 23, Hadith 43 | https://sunnah.com/bukhari:1283 | sahih-bukhari-23-funerals.md, p.1)

- **Full relevant English translation from the retrieved passage:**  
  “Narrated Anas bin Malik: The Prophet (ﷺ) passed by a woman who was weeping beside a grave. He told her to fear Allah and be patient. She said to him, ‘Go away, for you have not been afflicted with a calamity like mine.’ And she did not recognize him. Then she was informed that he was the Prophet (ﷺ) . so she went to the house of the Prophet (ﷺ) and there she did not find any guard. Then she said to him, ‘I did not recognize you.’ He said, ‘Verily, the patience is at the first stroke of a calamity’”  
  (Sahih al-Bukhari 1283 | Book 23, Hadith 43 | https://sunnah.com/bukhari:1283 | sahih-bukhari-23-funerals.md, p.1)

- **Narrator:** Anas bin Malik  
  (Sahih al-Bukhari 1283 | Book 23, Hadith 43 | https://sunnah.com/bukhari:1283 | sahih-bukhari-23-funerals.md, p.1)

</details>

<details>
<summary><strong>Test 3: Standing for a Jewish funeral procession (Hadiths 1311 / 1313)</strong></summary>

**Query:** In Sahih al-Bukhari Book 23 (Funerals), what did the Prophet say when he stood up for a passing funeral procession and was told it was the funeral of a Jew?

**Agent Response:**

The retrieved passages give two closely related reports:

- In the report where the Companions told the Prophet ﷺ that the funeral procession was that of a Jew, he said:
  - **Arabic:** “إِذَا رَأَيْتُمُ الْجَنَازَةَ فَقُومُوا”
  - **English translation:** “Whenever you see a funeral procession, you should stand up”
  - **Narrator:** Narrated Jabir bin `Abdullah
  - **Reference:** Sahih al-Bukhari 1311 | In-book reference: Book 23, Hadith 69 | https://sunnah.com/bukhari:1311 | (sahih-bukhari-23-funerals.md, p.1)

- In another related report, when told that it was the coffin of a Jew, he said:
  - **Arabic:** “أَلَيْسَتْ نَفْسًا”
  - **English translation:** “Is it not a living being (soul)?”
  - **Narrator:** Narrated `Abdur Rahman bin Abi Laila
  - **Reference:** Sahih al-Bukhari 1313 | In-book reference: Book 23, Hadith 70 | https://sunnah.com/bukhari:1313 | (sahih-bukhari-23-funerals.md, p.1)

</details>

<details>
<summary><strong>Test 4: Reward of one Qirat and two Qirats (Hadiths 1324 / 1325)</strong></summary>

**Query:** In Sahih al-Bukhari Book 23 (Funerals / Kitab al-Janaiz), what is the reward for attending a funeral prayer and following it until burial (one Qirat and two Qirats)? Include Arabic and citation.

**Agent Response:**

According to the retrieved passages from **Sahih al-Bukhari, Book 23 - Funerals (Al-Janaa’iz / كتاب الجنائز)**, the reward is as follows:

## 1. Main hadith on one Qirat and two Qirats

**English translation (exact from retrieved passage):**  
Narrated Abu Huraira:that Allah's Messenger (ﷺ) said, "Whoever attends the funeral procession till he offers the funeral prayer for it, will get a reward equal to one Qirat, and whoever accompanies it till burial, will get a reward equal to two Qirats." It was asked, "What are two Qirats?" He replied, "Like two huge mountains"

**Arabic text (exact from retrieved passage):**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مَسْلَمَةَ، قَالَ قَرَأْتُ عَلَى ابْنِ أَبِي ذِئْبٍ عَنْ سَعِيدِ بْنِ أَبِي سَعِيدٍ الْمَقْبُرِيِّ، عَنْ أَبِيهِ، أَنَّهُ سَأَلَ أَبَا هُرَيْرَةَ ـ رضى الله عنه ـ فَقَالَ سَمِعْتُ النَّبِيَّ صلى الله عليه وسلم. حَدَّثَنَا أَحْمَدُ بْنُ شَبِيبِ بْنِ سَعِيدٍ، قَالَ حَدَّثَنِي أَبِي، حَدَّثَنَا يُونُسُ، قَالَ ابْنُ شِهَابٍ وَحَدَّثَنِي عَبْدُ الرَّحْمَنِ الأَعْرَجُ، أَنَّ أَبَا هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم "مَنْ شَهِدَ الْجَنَازَةَ حَتَّى يُصَلِّيَ عَلَيْهَا فَلَهُ قِيرَاطٌ، وَمَنْ شَهِدَ حَتَّى تُدْفَنَ كَانَ لَهُ قِيرَاطَانِ". قِيلَ وَمَا الْقِيرَاطَانِ قَالَ "مِثْلُ الْجَبَلَيْنِ الْعَظِيمَيْنِ".

**Narrator:** Narrated Abu Huraira  
**Hadith number / reference:** Sahih al-Bukhari 1325 | In-book reference: Book 23, Hadith 81 | https://sunnah.com/bukhari:1325  
**Source/page:** sahih-bukhari-23-funerals.md, p.1

### Reward stated in this hadith

- **Attending the funeral procession until the funeral prayer is offered:** the reward is **one Qirat**.  
  Source: Sahih al-Bukhari 1325, sahih-bukhari-23-funerals.md, p.1.

- **Accompanying the funeral procession until burial:** the reward is **two Qirats**.  
  Source: Sahih al-Bukhari 1325, sahih-bukhari-23-funerals.md, p.1.

- **The meaning/description of two Qirats given in the hadith:** "Like two huge mountains."  
  Source: Sahih al-Bukhari 1325, sahih-bukhari-23-funerals.md, p.1.

---

## 2. Corroborating hadith in the same Book 23

**English translation (exact from retrieved passage):**  
Narrated Nafi`:Ibn `Umar was told that Abu Huraira said, "Whoever accompanies the funeral procession will have a reward equal to one Qirat." Ibn `Umar said, "Abu Huraira talks of a too enormous reward." Aisha attested Abu Huraira's narration and said, "I heard Allah's Messenger (ﷺ) saying like that." Ibn `Umar said, "We have lost numerous Qirats"

**Arabic text (exact from retrieved passage):**  
حَدَّثَنَا أَبُو النُّعْمَانِ، حَدَّثَنَا جَرِيرُ بْنُ حَازِمٍ، قَالَ سَمِعْتُ نَافِعًا، يَقُولُ حُدِّثَ ابْنُ عُمَرَ، أَنَّ أَبَا هُرَيْرَةَ ـ رضى الله عنهم ـ يَقُولُ مَنْ تَبِعَ جَنَازَةً فَلَهُ قِيرَاطٌ. فَقَالَ أَكْثَرَ أَبُو هُرَيْرَةَ عَلَيْنَا. فَصَدَّقَتْ ـ يَعْنِي عَائِشَةَ ـ أَبَا هُرَيْرَةَ وَقَالَتْ سَمِعْتُ رَسُولَ اللَّهِ صلى الله عليه وسلم يَقُولُهُ. فَقَالَ ابْنُ عُمَرَ ـ رضى الله عنهما ـ لَقَدْ فَرَّطْنَا فِي قَرَارِيطَ كَثِيرَةٍ.

**Narrator:** Narrated Nafi`  
**Hadith number / reference:** Sahih al-Bukhari 1324 | In-book reference: Book 23, Hadith 80 | https://sunnah.com/bukhari:1324  
**Source/page:** sahih-bukhari-23-funerals.md, p.1

This corroborates that Abu Huraira reported the reward of **one Qirat** for accompanying a funeral procession, and that **Aisha attested** to hearing the Prophet (ﷺ) say it.  
Source: Sahih al-Bukhari 1324, sahih-bukhari-23-funerals.md, p.1.

</details>

<details>
<summary><strong>Test 5: Punishment in the two graves (Hadiths 1361 / 1378)</strong></summary>

**Query:** In Sahih al-Bukhari Book 23 (Funerals), why were the two people in the two graves being punished when the Prophet passed by them according to Ibn Abbas?

**Agent Response:**

According to Ibn `Abbas, the two people in the two graves were being punished for **going about with calumnies/slander (النَّمِيمَة)** and for **not shielding/protecting himself from his urine**. In the Book 23 narrations, the Prophet ﷺ first said they were being tortured “not for a great thing to avoid,” then affirmed that they were being punished for these sins.

### 1. Sahih al-Bukhari 1378 - Book 23 (Funerals), Hadith 130
**Narrator:** Narrated Ibn `Abbas  
**Reference:** Sahih al-Bukhari 1378 | In-book reference: Book 23, Hadith 130 | https://sunnah.com/bukhari:1378  
**Source page:** (sahih-bukhari-23-funerals.md, p.1)

**English translation:**
> Narrated Ibn `Abbas:The Prophet (ﷺ) once passed by two graves and said, "They (the deceased persons in those graves) are being tortured not for a great thing to avoid." And then added, "Yes, (they are being punished for a big sin), for one of them used to go about with calumnies while the other never saved himself from being soiled with his urine." (Ibn `Abbas added): Then he took a green leaf of a date-palm) and split it into two pieces and fixed one piece on each grave and said, "May their punishment be abated till these (two pieces) get dry

**Arabic text:**
> حَدَّثَنَا قُتَيْبَةُ، حَدَّثَنَا جَرِيرٌ، عَنِ الأَعْمَشِ، عَنْ مُجَاهِدٍ، عَنْ طَاوُسٍ، قَالَ ابْنُ عَبَّاسٍ ـ رضى الله عنهما ـ مَرَّ النَّبِيُّ صلى الله عليه وسلم عَلَى قَبْرَيْنِ فَقَالَ ‏"‏ إِنَّهُمَا لَيُعَذَّبَانِ، وَمَا يُعَذَّبَانِ مِنْ كَبِيرٍ ـ ثُمَّ قَالَ ـ بَلَى أَمَّا أَحَدُهُمَا فَكَانَ يَسْعَى بِالنَّمِيمَةِ، وَأَمَّا أَحَدُهُمَا فَكَانَ لاَ يَسْتَتِرُ مِنْ بَوْلِهِ ‏"‏‏.‏ قَالَ ثُمَّ أَخَذَ عُودًا رَطْبًا فَكَسَرَهُ بِاثْنَتَيْنِ ثُمَّ غَرَزَ كُلَّ وَاحِدٍ مِنْهُمَا عَلَى قَبْرٍ، ثُمَّ قَالَ ‏"‏ لَعَلَّهُ يُخَفَّفُ عَنْهُمَا مَا لَمْ يَيْبَسَا ‏"‏‏.‏

### 2. Sahih al-Bukhari 1361 - Book 23 (Funerals), Hadith 114
**Narrator:** Narrated Ibn `Abbas  
**Reference:** Sahih al-Bukhari 1361 | In-book reference: Book 23, Hadith 114 | https://sunnah.com/bukhari:1361  
**Source page:** (sahih-bukhari-23-funerals.md, p.1)

**English translation:**
> Narrated Ibn `Abbas:The Prophet (ﷺ) once passed by two graves, and those two persons (in the graves) were being tortured. He said, "They are being tortured not for a great thing (to avoid). One of them never saved himself from being soiled with his urine, while the other went about committing slander (to make enmity between friends). He then took a green leaf of a date-palm tree split it into two pieces and fixed one on each grave. The people said, "O Allah's Messenger (ﷺ)! Why have you done so?" He replied, "I hope that their punishment may be lessened till they (the leaf) become dry

**Arabic text:**
> حَدَّثَنَا يَحْيَى، حَدَّثَنَا أَبُو مُعَاوِيَةَ، عَنِ الأَعْمَشِ، عَنْ مُجَاهِدٍ، عَنْ طَاوُسٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ عَنِ النَّبِيِّ صلى الله عليه وسلم أَنَّهُ مَرَّ بِقَبْرَيْنِ يُعَذَّبَانِ فَقَالَ ‏"‏ إِنَّهُمَا لَيُعَذَّبَانِ وَمَا يُعَذَّبَانِ فِي كَبِيرٍ أَمَّا أَحَدُهُمَا فَكَانَ لاَ يَسْتَتِرُ مِنَ الْبَوْلِ، وَأَمَّا الآخَرُ فَكَانَ يَمْشِي بِالنَّمِيمَةِ ‏"‏‏.‏ ثُمَّ أَخَذَ جَرِيدَةً رَطْبَةً فَشَقَّهَا بِنِصْفَيْنِ، ثُمَّ غَرَزَ فِي كُلِّ قَبْرٍ وَاحِدَةً‏.‏ فَقَالُوا يَا رَسُولَ اللَّهِ، لِمَ صَنَعْتَ هَذَا فَقَالَ ‏"‏ لَعَلَّهُ أَنْ يُخَفَّفُ عَنْهُمَا مَا لَمْ يَيْبَسَا ‏"‏‏.‏

</details>

<details>
<summary><strong>Test 6: Every child born on Fitra (Hadiths 1358 / 1359 / 1385)</strong></summary>

**Query:** In Sahih al-Bukhari Book 23 (Funerals), what did Abu Huraira narrate about every child being born on Fitra?

**Agent Response:**

In the retrieved passages from Sahih al-Bukhari, Book 23 (Funerals), Abu Huraira narrated that the Prophet (ﷺ) said every child is born upon the fitra (true faith of Islam), but his parents convert him to Judaism, Christianity, or Magianism; he compared this to an animal giving birth to a perfect animal and asked whether one sees any mutilation in it. (sahih-bukhari-23-funerals.md, p.1)

## Sahih al-Bukhari 1359
**Book:** 23 - Funerals (Al-Janaa'iz) (كتاب الجنائز)  
**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 1359 | In-book reference: Book 23, Hadith 112 | https://sunnah.com/bukhari:1359  
**Source/page:** (sahih-bukhari-23-funerals.md, p.1)

**English translation:**
Narrated Abu Huraira:Allah's Messenger (ﷺ) said, "Every child is born with a true faith of Islam (i.e. to worship none but Allah Alone) but his parents convert him to Judaism, Christianity or Magianism, as an animal delivers a perfect baby animal. Do you find it mutilated?" Then Abu Huraira recited the holy verses: "The pure Allah's Islamic nature (true faith of Islam) (i.e. worshipping none but Allah) with which He has created human beings. No change let there be in the religion of Allah (i.e. joining none in worship with Allah). That is the straight religion (Islam) but most of men know, not

**Arabic text:**
حَدَّثَنَا عَبْدَانُ، أَخْبَرَنَا عَبْدُ اللَّهِ، أَخْبَرَنَا يُونُسُ، عَنِ الزُّهْرِيِّ، أَخْبَرَنِي أَبُو سَلَمَةَ بْنُ عَبْدِ الرَّحْمَنِ، أَنَّ أَبَا هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏"‏ مَا مِنْ مَوْلُودٍ إِلاَّ يُولَدُ عَلَى الْفِطْرَةِ، فَأَبَوَاهُ يُهَوِّدَانِهِ أَوْ يُنَصِّرَانِهِ أَوْ يُمَجِّسَانِهِ، كَمَا تُنْتَجُ الْبَهِيمَةُ بَهِيمَةً جَمْعَاءَ، هَلْ تُحِسُّونَ فِيهَا مِنْ جَدْعَاءَ ‏"‏‏.‏ ثُمَّ يَقُولُ أَبُو هُرَيْرَةَ ـ رضى الله عنه ‏{‏فِطْرَةَ اللَّهِ الَّتِي فَطَرَ النَّاسَ عَلَيْهَا لاَ تَبْدِيلَ لِخَلْقِ اللَّهِ ذَلِكَ الدِّينُ الْقَيِّمُ‏}‏

---

## Sahih al-Bukhari 1385
**Book:** 23 - Funerals (Al-Janaa'iz) (كتاب الجنائز)  
**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 1385 | In-book reference: Book 23, Hadith 137 | https://sunnah.com/bukhari:1385  
**Source/page:** (sahih-bukhari-23-funerals.md, p.1)

**English translation:**
Narrated Abu Huraira:The Prophet (ﷺ) said, "Every child is born with a true faith of Islam (i.e. to worship none but Allah Alone) and his parents convert him to Judaism or Christianity or Magianism, as an animal delivers a perfect baby animal. Do you find it mutilated?

**Arabic text:**
حَدَّثَنَا آدَمُ، حَدَّثَنَا ابْنُ أَبِي ذِئْبٍ، عَنِ الزُّهْرِيِّ، عَنْ أَبِي سَلَمَةَ بْنِ عَبْدِ الرَّحْمَنِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ كُلُّ مَوْلُودٍ يُولَدُ عَلَى الْفِطْرَةِ، فَأَبَوَاهُ يُهَوِّدَانِهِ أَوْ يُنَصِّرَانِهِ أَوْ يُمَجِّسَانِهِ، كَمَثَلِ الْبَهِيمَةِ تُنْتَجُ الْبَهِيمَةَ، هَلْ تَرَى فِيهَا جَدْعَاءَ ‏"‏‏.‏

---

## Sahih al-Bukhari 1358 (includes Abu Huraira’s narration)
**Book:** 23 - Funerals (Al-Janaa'iz) (كتاب الجنائز)  
**Narrator:** Narrated Ibn Shihab  
**Reference:** Sahih al-Bukhari 1358 | In-book reference: Book 23, Hadith 111 | https://sunnah.com/bukhari:1358  
**Source/page:** (sahih-bukhari-23-funerals.md, p.1)

**English translation:**
Narrated Ibn Shihab:The funeral prayer should be offered for every child even if he were the son of a prostitute as he was born with a true faith of Islam (i.e. to worship none but Allah Alone). If his parents are Muslims, particularly the father, even if his mother were a non-Muslim, and if he after the delivery cries (even once) before his death (i.e. born alive) then the funeral prayer must be offered. And if the child does not cry after his delivery (i.e. born dead) then his funeral prayer should not be offered, and he will be considered as a miscarriage. Abu Huraira, narrated that the Prophet (ﷺ) said, "Every child is born with a true faith (i.e. to worship none but Allah Alone) but his parents convert him to Judaism or to Christianity or to Magianism, as an animal delivers a perfect baby animal. Do you find it mutilated?" Then Abu Huraira recited the holy verses: 'The pure Allah's Islamic nature (true faith i.e. to worship none but Allah Alone), with which He has created human beings

**Arabic text:**
حَدَّثَنَا أَبُو الْيَمَانِ، أَخْبَرَنَا شُعَيْبٌ، قَالَ ابْنُ شِهَابٍ يُصَلَّى عَلَى كُلِّ مَوْلُودٍ مُتَوَفًّى وَإِنْ كَانَ لِغَيَّةٍ، مِنْ أَجْلِ أَنَّهُ وُلِدَ عَلَى فِطْرَةِ الإِسْلاَمِ، يَدَّعِي أَبَوَاهُ الإِسْلاَمَ أَوْ أَبُوهُ خَاصَّةً، وَإِنْ كَانَتْ أُمُّهُ عَلَى غَيْرِ الإِسْلاَمِ، إِذَا اسْتَهَلَّ صَارِخًا صُلِّيَ عَلَيْهِ، وَلاَ يُصَلَّى عَلَى مَنْ لاَ يَسْتَهِلُّ مِنْ أَجْلِ أَنَّهُ سِقْطٌ، فَإِنَّ أَبَا هُرَيْرَةَ ـ رضى الله عنه ـ كَانَ يُحَدِّثُ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏"‏ مَا مِنْ مَوْلُودٍ إِلاَّ يُولَدُ عَلَى الْفِطْرَةِ، فَأَبَوَاهُ يُهَوِّدَانِهِ أَوْ يُنَصِّرَانِهِ أَوْ يُمَجِّسَانِهِ، كَمَا تُنْتَجُ الْبَهِيمَةُ بَهِيمَةً جَمْعَاءَ هَلْ تُحِسُّونَ فِيهَا مِنْ جَدْعَاءَ ‏"‏‏.‏ ثُمَّ يَقُولُ أَبُو هُرَيْرَةَ ـ رضى الله عنه – ‏{‏فِطْرَةَ اللَّهِ الَّتِي فَطَرَ النَّاسَ عَلَيْهَا‏}‏ الآيَةَ‏.‏

</details>

<details>
<summary><strong>Test 7: End boundary (Do not abuse the dead, Hadith 1393)</strong></summary>

**Query:** In Sahih al-Bukhari Book 23 (Funerals), what did the Prophet say about abusing the dead according to Aisha? Include Arabic and citation.

**Agent Response:**

According to `Aisha, the Prophet (ﷺ) said:

**Arabic:**  
“لاَ تَسُبُّوا الأَمْوَاتَ فَإِنَّهُمْ قَدْ أَفْضَوْا إِلَى مَا قَدَّمُوا”

**English translation:**  
“Don't abuse the dead, because they have reached the result of what they forwarded.”

**Narrator:** Narrated `Aisha  
**Hadith number:** Sahih al-Bukhari 1393  
**In-book reference:** Book 23, Hadith 147  
**Reference:** https://sunnah.com/bukhari:1393  
**Source:** sahih-bukhari-23-funerals.md, p.1

</details>

<details>
<summary><strong>Test 8: Cross-lingual Malay (Patience at first stroke, Hadith 1283)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab al-Janaiz (Book 23), bilakah kesabaran yang sebenar menurut sabda Nabi kepada wanita yang menangis di tepi kubur? Sertakan teks Arab dan rujukan.

**Agent Response:**

Kesabaran yang sebenar menurut sabda Nabi ﷺ kepada wanita yang menangis di tepi kubur adalah **pada saat pertama kali ditimpa musibah/kejutan**, yaitu **الصَّدْمَةِ الأُولَى** - “the first stroke of a calamity.”

## Hadis utama

**Sahih al-Bukhari 1283**  
- **Narrator:** Narrated Anas bin Malik  
- **Reference:** Sahih al-Bukhari 1283 | In-book reference: Book 23, Hadith 43 | https://sunnah.com/bukhari:1283 | source: sahih-bukhari-23-funerals.md, p.1  

**English translation:**  
Narrated Anas bin Malik:The Prophet (ﷺ) passed by a woman who was weeping beside a grave. He told her to fear Allah and be patient. She said to him, "Go away, for you have not been afflicted with a calamity like mine." And she did not recognize him. Then she was informed that he was the Prophet (ﷺ) . so she went to the house of the Prophet (ﷺ) and there she did not find any guard. Then she said to him, "I did not recognize you." He said, "Verily, the patience is at the first stroke of a calamity

**Arabic text:**  
```text
حَدَّثَنَا آدَمُ، حَدَّثَنَا شُعْبَةُ، حَدَّثَنَا ثَابِتٌ، عَنْ أَنَسِ بْنِ مَالِكٍ ـ رضى الله عنه ـ قَالَ مَرَّ النَّبِيُّ صلى الله عليه وسلم بِامْرَأَةٍ تَبْكِي عِنْدَ قَبْرٍ فَقَالَ ‏"‏ اتَّقِي اللَّهَ وَاصْبِرِي ‏"‏‏.‏ قَالَتْ إِلَيْكَ عَنِّي، فَإِنَّكَ لَمْ تُصَبْ بِمُصِيبَتِي، وَلَمْ تَعْرِفْهُ‏.‏ فَقِيلَ لَهَا إِنَّهُ النَّبِيُّ صلى الله عليه وسلم‏.‏ فَأَتَتْ باب النَّبِيِّ صلى الله عليه وسلم فَلَمْ تَجِدْ عِنْدَهُ بَوَّابِينَ فَقَالَتْ لَمْ أَعْرِفْكَ‏.‏ فَقَالَ ‏"‏ إِنَّمَا الصَّبْرُ عِنْدَ الصَّدْمَةِ الأُولَى ‏"‏‏.‏
```

## Hadis pendukung dalam Kitab al-Janaiz (Book 23)

**Sahih al-Bukhari 1302**  
- **Narrator:** Narrated Anas  
- **Reference:** Sahih al-Bukhari 1302 | In-book reference: Book 23, Hadith 60 | https://sunnah.com/bukhari:1302 | source: sahih-bukhari-23-funerals.md, p.1  

**English translation:**  
Narrated Anas:The Prophet (ﷺ) said, "The real patience is at the first stroke of a calamity

**Arabic text:**  
```text
حَدَّثَنَا مُحَمَّدُ بْنُ بَشَّارٍ، حَدَّثَنَا غُنْدَرٌ، حَدَّثَنَا شُعْبَةُ، عَنْ ثَابِتٍ، قَالَ سَمِعْتُ أَنَسًا ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏"‏ الصَّبْرُ عِنْدَ الصَّدْمَةِ الأُولَى ‏"‏‏.‏
```

Jadi, kesabaran yang sebenar adalah **الصَّبْرُ عِنْدَ الصَّدْمَةِ الأُولَى**: “the patience is at the first stroke of a calamity.”

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay (One and two Qirats, Hadiths 1324 / 1325)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Book 23, apakah ganjaran mengiringi jenazah sehingga disolatkan dan dikebumikan (satu qirat dan dua qirat)? Sertakan rujukan.

**Agent Response:**

Dalam **Sahih al-Bukhari, Book 23 - Funerals (Al-Janaa'iz / كتاب الجنائز)**, ganjaran mengiringi jenazah sehingga disolatkan dan dikebumikan adalah seperti berikut:

## 1) Hadith 1325: Satu qirat jika solat, dua qirat jika sampai pengkebumian

**Arabic:**

> "مَنْ شَهِدَ الْجَنَازَةَ حَتَّى يُصَلِّيَ عَلَيْهَا فَلَهُ قِيرَاطٌ، وَمَنْ شَهِدَ حَتَّى تُدْفَنَ كَانَ لَهُ قِيرَاطَانِ". قِيلَ وَمَا الْقِيرَاطَانِ قَالَ "مِثْلُ الْجَبَلَيْنِ الْعَظِيمَيْنِ".

**English translation:**

> "Whoever attends the funeral procession till he offers the funeral prayer for it, will get a reward equal to one Qirat, and whoever accompanies it till burial, will get a reward equal to two Qirats." It was asked, "What are two Qirats?" He replied, "Like two huge mountains".

**Narrator:** Narrated Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1325  
**In-book reference:** Book 23, Hadith 81  
**Source link:** https://sunnah.com/bukhari:1325  
**File/page:** `sahih-bukhari-23-funerals.md, p.1`

---

## 2) Hadith 1324: Penegasan tentang satu qirat bagi yang mengiringi jenazah

**Arabic:**

> "حُدِّثَ ابْنُ عُمَرَ، أَنَّ أَبَا هُرَيْرَةَ ـ رضى الله عنهم ـ يَقُولُ مَنْ تَبِعَ جَنَازَةً فَلَهُ قِيرَاطٌ. فَقَالَ أَكْثَرَ أَبُو هُرَيْرَةَ عَلَيْنَا. فَصَدَّقَتْ ـ يَعْنِي عَائِشَةَ ـ أَبَا هُرَيْرَةَ وَقَالَتْ سَمِعْتُ رَسُولَ اللَّهِ صلى الله عليه وسلم يَقُولُهُ. فَقَالَ ابْنُ عُمَرَ ـ رضى الله عنهما ـ لَقَدْ فَرَّطْنَا فِي قَرَارِيطَ كَثِيرَةٍ."

**English translation:**

> "Narrated Nafi`: Ibn `Umar was told that Abu Huraira said, 'Whoever accompanies the funeral procession will have a reward equal to one Qirat.' Ibn `Umar said, 'Abu Huraira talks of a too enormous reward.' Aisha attested Abu Huraira's narration and said, 'I heard Allah's Messenger (ﷺ) saying like that.' Ibn `Umar said, 'We have lost numerous Qirats'."

**Narrator:** Narrated Nafi`  
**Hadith number:** Sahih al-Bukhari 1324  
**In-book reference:** Book 23, Hadith 80  
**Source link:** https://sunnah.com/bukhari:1324  
**File/page:** `sahih-bukhari-23-funerals.md, p.1`

---

### Ringkasan jawapan
Berdasarkan **Sahih al-Bukhari 1325** dalam **Book 23 (Al-Janaa'iz)**:

- **Menghadiri/mengiringi jenazah sehingga solat jenazah dilakukan:** ganjaran **satu qirat**.
- **Mengiringi jenazah sehingga selesai pengkebumian:** ganjaran **dua qirat**.
- **Dua qirat itu** dijelaskan oleh Nabi ﷺ sebagai **seperti dua gunung yang besar**.

Rujukan utama: **Sahih al-Bukhari 1325 | Book 23, Hadith 81 | `sahih-bukhari-23-funerals.md, p.1`**.  
Penegasan tambahan: **Sahih al-Bukhari 1324 | Book 23, Hadith 80 | `sahih-bukhari-23-funerals.md, p.1`**.

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 24: Obligatory Charity Tax / Zakat)</strong></summary>

**Query:** In Sahih al-Bukhari Book 24 (Obligatory Charity Tax / Zakat), what did the Prophet instruct Muadh bin Jabal when sending him to Yemen regarding Zakat?

**Agent Response:**

I don’t have that in the knowledge base. The retrieved passages do not include Sahih al-Bukhari Book 24 (Obligatory Charity Tax / Zakat) or the narration about the Prophet’s instruction to Muadh bin Jabal when sending him to Yemen regarding Zakat.

</details>
