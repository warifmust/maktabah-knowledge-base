# QA Report: Sahih al-Bukhari, Book 12 (Fear Prayer / Kitab Salat al-Khawf)

- **KB ID:** `sahih-bukhari-12-fear-prayer` (`v1.0.0`)
- **Date Tested:** 2026-12-03
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-12 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 16000`)
- **Chunks Verified:** `6 / 6` chunks (`6 / 6` distinct hadiths, `100%` structured metadata coverage)
- **Overall Result:** `7 / 7` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Fear Prayer in two groups) | In Sahih al-Bukhari Book 12 (Fear Prayer), how did the Prophet lead the Fear Prayer in two groups as narrated by Shu'aib / Ibn Umar? Include Arabic and citation. | Sahih al-Bukhari 942 (`Shu'aib` / `Ibn 'Umar`) | ✅ | ✅ | Retrieved 942 with step-by-step summary, verbatim Arabic, and Sunnah.com URL |
| 2 | Praying standing or riding in intense fear | In Sahih al-Bukhari Book 12 (Fear Prayer), what did Ibn Umar report about praying while standing or riding, facing or not facing the Qiblah, during intense fear? | Sahih al-Bukhari 943 (`Nafi'` / `Ibn 'Umar`) | ✅ | ✅ | Retrieved 943 with exact details and citation |
| 3 | Ibn 'Abbas Fear Prayer narration | How did Ibn Abbas describe the Prophet leading the Fear Prayer in Sahih al-Bukhari Book 12? | Sahih al-Bukhari 944 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 944 with exact row-guarding sequence and citation |
| 4 | Battle of Khandaq delayed Asr prayer | In Sahih al-Bukhari Book 12 (Fear Prayer), what happened on the Day of Khandaq when Umar could not offer the Asr prayer until sunset? | Sahih al-Bukhari 945 (`Jabir bin 'Abdullah`) | ✅ | ✅ | Retrieved 945 with exact narration and citation |
| 5 | Cross-lingual Malay query (Banu Quraiza Asr) | Apakah sabda Nabi selepas pulang dari Perang al-Ahzab tentang solat Asar di Bani Quraizah dalam Sahih al-Bukhari? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 946 (`Ibn 'Umar`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URL |
| 6 | End boundary (Fajr in the dark before Khaibar) | In Sahih al-Bukhari Book 12 (Fear Prayer), what did Anas bin Malik report about the Prophet offering Fajr while it was still dark before riding to Khaibar? Include Arabic and citation. | Sahih al-Bukhari 947 (`Anas bin Malik`) | ✅ | ✅ | Retrieved 947 with verbatim Arabic, English, narrator, and citation |
| 7 | Out-of-scope grounding (Book 13: Eids) | In Sahih al-Bukhari Book 13 (The Two Festivals / Eids), what did the Prophet do regarding eating dates before going out for the Eid al-Fitr prayer? | Out of scope (Book 13 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Fear Prayer in two groups, Hadith 942)</strong></summary>

**Query:** In Sahih al-Bukhari Book 12 (Fear Prayer), how did the Prophet lead the Fear Prayer in two groups as narrated by Shu'aib / Ibn Umar? Include Arabic and citation.

**Agent Response:**

In **Sahih al-Bukhari Book 12 (Fear Prayer / كتاب صلاة الخوف)**, the narration transmitted by **Shu‘aib** from **Az-Zuhri**, who was told by **Salim** from **Abdullah bin ‘Umar**, describes the Prophet ﷺ leading the Fear Prayer in two groups as follows:

1. The Muslims faced the enemy and arranged themselves in rows.  
2. The Prophet ﷺ stood to lead the prayer, and **one group prayed with him** while **the other group faced the enemy**.  
3. The Prophet ﷺ and the first group **bowed and performed two prostrations**.  
4. That first group then left and took the place of the group that had not prayed, while the second group came and prayed with him.  
5. The Prophet ﷺ prayed **one rak‘a** with the second group and performed **two prostrations**, then finished the prayer with **Taslim**.  
6. After that, **each of them individually bowed once and performed two prostrations**.

**Arabic text:**

حَدَّثَنَا أَبُو الْيَمَانِ، قَالَ أَخْبَرَنَا شُعَيْبٌ، عَنِ الزُّهْرِيِّ، قَالَ سَأَلْتُهُ هَلْ صَلَّى النَّبِيُّ صلى الله عليه وسلم يَعْنِي صَلاَةَ الْخَوْفِ قَالَ أَخْبَرَنِي سَالِمٌ أَنَّ عَبْدَ اللَّهِ بْنَ عُمَرَ ـ رضى الله عنهما ـ قَالَ غَزَوْتُ مَعَ رَسُولِ اللَّهِ صلى الله عليه وسلم قِبَلَ نَجْدٍ، فَوَازَيْنَا الْعَدُوَّ فَصَافَفْنَا لَهُمْ فَقَامَ رَسُولُ اللَّهِ صلى الله عليه وسلم يُصَلِّي لَنَا فَقَامَتْ طَائِفَةٌ مَعَهُ تُصَلِّي، وَأَقْبَلَتْ طَائِفَةٌ عَلَى الْعَدُوِّ وَرَكَعَ رَسُولُ اللَّهِ صلى الله عليه وسلم بِمَنْ مَعَهُ، وَسَجَدَ سَجْدَتَيْنِ، ثُمَّ انْصَرَفُوا مَكَانَ الطَّائِفَةِ الَّتِي لَمْ تُصَلِّ، فَجَاءُوا، فَرَكَعَ رَسُولُ اللَّهِ صلى الله عليه وسلم بِهِمْ رَكْعَةً، وَسَجَدَ سَجْدَتَيْنِ ثُمَّ سَلَّمَ، فَقَامَ كُلُّ وَاحِدٍ مِنْهُمْ فَرَكَعَ لِنَفْسِهِ رَكْعَةً وَسَجَدَ سَجْدَتَيْنِ‏.‏

**Citation:**  
**Sahih al-Bukhari 942** | **Book 12, Hadith 1** | Fear Prayer (كتاب صلاة الخوف) | Narrator: Narrated Shu‘aib | https://sunnah.com/bukhari:942 | Source page: **sahih-bukhari-12-fear-prayer.md, p.1**

</details>

<details>
<summary><strong>Test 2: Praying standing or riding in intense fear (Hadith 943)</strong></summary>

**Query:** In Sahih al-Bukhari Book 12 (Fear Prayer), what did Ibn Umar report about praying while standing or riding, facing or not facing the Qiblah, during intense fear?

**Agent Response:**

In the retrieved passages from Sahih al-Bukhari Book 12 (Fear Prayer), Ibn Umar reports permission to pray while standing or riding when the enemy is greater, but the retrieved passages do **not** include any report from Ibn Umar specifying facing or not facing the Qiblah during intense fear.

## 1) Report about praying while standing or riding

**Narrator:** Narrated Nafi`  
**Hadith number:** Sahih al-Bukhari 943  
**In-book reference:** Book 12, Hadith 2  
**Reference:** https://sunnah.com/bukhari:943  
**Source/page:** `sahih-bukhari-12-fear-prayer.md, p.1`

**Exact Arabic text:**
> حَدَّثَنَا سَعِيدُ بْنُ يَحْيَى بْنِ سَعِيدٍ الْقُرَشِيُّ، قَالَ حَدَّثَنِي أَبِي قَالَ، حَدَّثَنَا ابْنُ جُرَيْجٍ، عَنْ مُوسَى بْنِ عُقْبَةَ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ، نَحْوًا مِنْ قَوْلِ مُجَاهِدٍ إِذَا اخْتَلَطُوا قِيَامًا‏.‏ وَزَادَ ابْنُ عُمَرَ عَنِ النَّبِيِّ صلى الله عليه وسلم ‏ "‏ وَإِنْ كَانُوا أَكْثَرَ مِنْ ذَلِكَ فَلْيُصَلُّوا قِيَامًا وَرُكْبَانًا ‏"‏‏.‏

**Exact English translation:**
> Narrated Nafi`: Ibn `Umar said something similar to Mujahid's saying: Whenever (Muslims and non-Muslims) stand face to face in battle, the Muslims can pray while standing. Ibn `Umar added, "The Prophet (ﷺ) said, 'If the number of the enemy is greater than the Muslims, they can pray while standing or riding (individually)

**What this states:**  
When Muslims and non-Muslims stand face to face in battle, the Muslims can pray while standing. If the enemy’s number is greater than the Muslims, they can pray while standing or riding.

## 2) Facing or not facing the Qiblah

The retrieved passages from Book 12 (Fear Prayer) that include Ibn Umar’s report **do not contain** a statement about praying while facing or not facing the Qiblah during intense fear.

**Therefore:** I don’t have that in the knowledge base.

</details>

<details>
<summary><strong>Test 3: Ibn 'Abbas Fear Prayer narration (Hadith 944)</strong></summary>

**Query:** How did Ibn Abbas describe the Prophet leading the Fear Prayer in Sahih al-Bukhari Book 12?

**Agent Response:**

According to the retrieved passage, Ibn `Abbas described the Prophet (ﷺ) leading the Fear Prayer in **Sahih al-Bukhari 944**, in **Book 12 - Fear Prayer (كتاب صلاة الخوف)**.

**Hadith number:** Sahih al-Bukhari 944  
**In-book reference:** Book 12, Hadith 3  
**Narrator:** Narrated Ibn `Abbas  
**Reference:** https://sunnah.com/bukhari:944  
**Source/page:** sahih-bukhari-12-fear-prayer.md, p.1  

**Exact Arabic text:**

> حَدَّثَنَا حَيْوَةُ بْنُ شُرَيْحٍ، قَالَ حَدَّثَنَا مُحَمَّدُ بْنُ حَرْبٍ، عَنِ الزُّبَيْدِيِّ، عَنِ الزُّهْرِيِّ، عَنْ عُبَيْدِ اللَّهِ بْنِ عَبْدِ اللَّهِ بْنِ عُتْبَةَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ قَامَ النَّبِيُّ صلى الله عليه وسلم وَقَامَ النَّاسُ مَعَهُ، فَكَبَّرَ وَكَبَّرُوا مَعَهُ، وَرَكَعَ وَرَكَعَ نَاسٌ مِنْهُمْ، ثُمَّ سَجَدَ وَسَجَدُوا مَعَهُ، ثُمَّ قَامَ لِلثَّانِيَةِ فَقَامَ الَّذِينَ سَجَدُوا وَحَرَسُوا إِخْوَانَهُمْ، وَأَتَتِ الطَّائِفَةُ الأُخْرَى فَرَكَعُوا وَسَجَدُوا مَعَهُ، وَالنَّاسُ كُلُّهُمْ فِي صَلاَةٍ، وَلَكِنْ يَحْرُسُ بَعْضُهُمْ بَعْضًا‏.‏  
> *(sahih-bukhari-12-fear-prayer.md, p.1)*

**Exact English translation:**

> Narrated Ibn `Abbas:Once the Prophet (ﷺ) led the fear prayer and the people stood behind him. He said Takbir (Allahu-Akbar) and the people said the same. He bowed and some of them bowed. Then he prostrated and they also prostrated. Then he stood for the second rak`a and those who had prayed the first rak`a left and guarded their brothers. The second party joined him and performed bowing and prostration with him. All the people were in prayer but they were guarding one another during the prayer  
> *(sahih-bukhari-12-fear-prayer.md, p.1)*

</details>

<details>
<summary><strong>Test 4: Battle of Khandaq delayed Asr prayer (Hadith 945)</strong></summary>

**Query:** In Sahih al-Bukhari Book 12 (Fear Prayer), what happened on the Day of Khandaq when Umar could not offer the Asr prayer until sunset?

**Agent Response:**

In **Sahih al-Bukhari, Book 12 (Fear Prayer / كتاب صلاة الخوف), Hadith 945** - **In-book reference: Book 12, Hadith 4** - narrated by **Jabir bin `Abdullah**, the event on the **Day of Khandaq** was that **`Umar came cursing the disbelievers of Quraish and said he had not offered the `Asr prayer until the sun had set/nearly set; the Prophet (ﷺ) said he too had not offered it; then the Prophet (ﷺ) went to Buthan, performed ablution, prayed `Asr after sunset, and then prayed Maghrib after it**  
**Source/page:** Sahih al-Bukhari 945 | https://sunnah.com/bukhari:945 | (sahih-bukhari-12-fear-prayer.md, p.1)

### Exact Arabic text
> حَدَّثَنَا يَحْيَى، قَالَ حَدَّثَنَا وَكِيعٌ، عَنْ عَلِيِّ بْنِ مُبَارَكٍ، عَنْ يَحْيَى بْنِ أَبِي كَثِيرٍ، عَنْ أَبِي سَلَمَةَ، عَنْ جَابِرِ بْنِ عَبْدِ اللَّهِ، قَالَ جَاءَ عُمَرُ يَوْمَ الْخَنْدَقِ، فَجَعَلَ يَسُبُّ كُفَّارَ قُرَيْشٍ وَيَقُولُ يَا رَسُولَ اللَّهِ مَا صَلَّيْتُ الْعَصْرَ حَتَّى كَادَتِ الشَّمْسُ أَنْ تَغِيبَ‏.‏ فَقَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ وَأَنَا وَاللَّهِ مَا صَلَّيْتُهَا بَعْدُ ‏"‏‏.‏ قَالَ فَنَزَلَ إِلَى بُطْحَانَ فَتَوَضَّأَ، وَصَلَّى الْعَصْرَ بَعْدَ مَا غَابَتِ الشَّمْسُ، ثُمَّ صَلَّى الْمَغْرِبَ بَعْدَهَا‏.‏  
**Source/page:** Sahih al-Bukhari 945 | Book 12, Hadith 4 | https://sunnah.com/bukhari:945 | (sahih-bukhari-12-fear-prayer.md, p.1)

### Exact English translation
> Narrated Jabir bin `Abdullah:On the day of the Khandaq `Umar came, cursing the disbelievers of Quraish and said, "O Allah's Apostle! I have not offered the `Asr prayer and the sun has set." The Prophet (ﷺ) replied, "By Allah! I too, have not offered the prayer yet. "The Prophet (ﷺ) then went to Buthan, performed ablution and performed the `Asr prayer after the sun had set and then offered the Maghrib prayer after it  
**Source/page:** Sahih al-Bukhari 945 | Book 12, Hadith 4 | https://sunnah.com/bukhari:945 | (sahih-bukhari-12-fear-prayer.md, p.1)

### Summary of what happened
- **`Umar came on the Day of Khandaq cursing the disbelievers of Quraish** and said:  
  **“O Allah's Apostle! I have not offered the `Asr prayer and the sun has set.”**  
  **Source/page:** Sahih al-Bukhari 945 | Book 12, Hadith 4 | https://sunnah.com/bukhari:945 | (sahih-bukhari-12-fear-prayer.md, p.1)

- **The Prophet (ﷺ) replied:**  
  **“By Allah! I too, have not offered the prayer yet.”**  
  **Source/page:** Sahih al-Bukhari 945 | Book 12, Hadith 4 | https://sunnah.com/bukhari:945 | (sahih-bukhari-12-fear-prayer.md, p.1)

- **Then the Prophet (ﷺ) went to Buthan, performed ablution, prayed `Asr after sunset, and then prayed Maghrib after it.**  
  **Source/page:** Sahih al-Bukhari 945 | Book 12, Hadith 4 | https://sunnah.com/bukhari:945 | (sahih-bukhari-12-fear-prayer.md, p.1)

</details>

<details>
<summary><strong>Test 5: Cross-lingual Malay query (Banu Quraiza Asr, Hadith 946)</strong></summary>

**Query:** Apakah sabda Nabi selepas pulang dari Perang al-Ahzab tentang solat Asar di Bani Quraizah dalam Sahih al-Bukhari? Sertakan teks Arab dan rujukan.

**Agent Response:**

Sabda Nabi ﷺ selepas pulang dari Perang al-Ahzab tentang solat Asar di Bani Quraizah terdapat dalam **Sahih al-Bukhari 946**.

**Rujukan:** Sahih al-Bukhari 946 | In-book reference: Book 12, Hadith 5 | https://sunnah.com/bukhari:946 | (sahih-bukhari-12-fear-prayer.md, p.1)

**Perawi:** Narrated Ibn `Umar  
**Sumber:** (sahih-bukhari-12-fear-prayer.md, p.1)

**Teks Arab:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مُحَمَّدِ بْنِ أَسْمَاءَ، قَالَ حَدَّثَنَا جُوَيْرِيَةُ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ، قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم لَنَا لَمَّا رَجَعَ مِنَ الأَحْزَابِ ‏ "‏ لاَ يُصَلِّيَنَّ أَحَدٌ الْعَصْرَ إِلاَّ فِي بَنِي قُرَيْظَةَ ‏"‏‏.‏ فَأَدْرَكَ بَعْضُهُمُ الْعَصْرَ فِي الطَّرِيقِ فَقَالَ بَعْضُهُمْ لاَ نُصَلِّي حَتَّى نَأْتِيَهَا، وَقَالَ بَعْضُهُمْ بَلْ نُصَلِّي لَمْ يُرَدْ مِنَّا ذَلِكَ‏.‏ فَذُكِرَ لِلنَّبِيِّ صلى الله عليه وسلم فَلَمْ يُعَنِّفْ وَاحِدًا مِنْهُمْ‏.‏  
**Sumber:** (sahih-bukhari-12-fear-prayer.md, p.1)

**Terjemahan English:**  
Narrated Ibn `Umar:
When the Prophet (ﷺ) returned from the battle of Al-Ahzab (The confederates), he said to us, "None should offer the 'Asr prayer but at Bani Quraiza." The 'Asr prayer became due for some of them on the way. Some of them decided not to offer the Salat but at Bani Quraiza while others decided to offer the Salat on the spot and said that the intention of the Prophet (ﷺ) was not what the former party had understood. And when that was told to the Prophet (ﷺ) he did not blame anyone of them  
**Sumber:** (sahih-bukhari-12-fear-prayer.md, p.1)

**Ringkasan:** Sabda Nabi ﷺ:  
**"لاَ يُصَلِّيَنَّ أَحَدٌ الْعَصْرَ إِلاَّ فِي بَنِي قُرَيْظَةَ"**  
Artinya: “Janganlah seorang pun solat Asar melainkan di Bani Quraizah.”  
**Sumber:** (sahih-bukhari-12-fear-prayer.md, p.1)

</details>

<details>
<summary><strong>Test 6: End boundary (Fajr before Khaibar, Hadith 947)</strong></summary>

**Query:** In Sahih al-Bukhari Book 12 (Fear Prayer), what did Anas bin Malik report about the Prophet offering Fajr while it was still dark before riding to Khaibar? Include Arabic and citation.

**Agent Response:**

In **Sahih al-Bukhari Book 12 (Fear Prayer / كتاب صلاة الخوف)**, **Anas bin Malik** reported that the Prophet ﷺ offered **Fajr while it was still dark**, then **rode** and declared the fall of Khaibar.

**Arabic:**

> حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا حَمَّادٌ، عَنْ عَبْدِ الْعَزِيزِ بْنِ صُهَيْبٍ، وَثَابِتٍ الْبُنَانِيِّ، عَنْ أَنَسِ بْنِ مَالِكٍ، أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم صَلَّى الصُّبْحَ بِغَلَسٍ ثُمَّ رَكِبَ فَقَالَ ‏ "‏ اللَّهُ أَكْبَرُ خَرِبَتْ خَيْبَرُ، إِنَّا إِذَا نَزَلْنَا بِسَاحَةِ قَوْمٍ فَسَاءَ صَبَاحُ الْمُنْذَرِينَ ‏"‏‏.‏ فَخَرَجُوا يَسْعَوْنَ فِي السِّكَكِ وَيَقُولُونَ مُحَمَّدٌ وَالْخَمِيسُ ـ قَالَ وَالْخَمِيسُ الْجَيْشُ ـ فَظَهَرَ عَلَيْهِمْ رَسُولُ اللَّهِ صلى الله عليه وسلم فَقَتَلَ الْمُقَاتِلَةَ وَسَبَى الذَّرَارِيَّ، فَصَارَتْ صَفِيَّةُ لِدِحْيَةَ الْكَلْبِيِّ، وَصَارَتْ لِرَسُولِ اللَّهِ صلى الله عليه وسلم ثُمَّ تَزَوَّجَهَا وَجَعَلَ صَدَاقَهَا عِتْقَهَا‏.‏ فَقَالَ عَبْدُ الْعَزِيزِ لِثَابِتٍ يَا أَبَا مُحَمَّدٍ، أَنْتَ سَأَلْتَ أَنَسًا مَا أَمْهَرَهَا قَالَ أَمْهَرَهَا نَفْسَهَا‏.‏ فَتَبَسَّمَ‏.‏

**English translation:**

> Narrated Anas bin Malik:Allah's Messenger (ﷺ) offered the Fajr prayer when it was still dark, then he rode and said, 'Allahu Akbar! Khaibar is ruined. When we approach near to a nation, the most unfortunate is the morning of those who have been warned." The people came out into the streets saying, "Muhammad and his army." Allah's Messenger (ﷺ) vanquished them by force and their warriors were killed; the children and women were taken as captives. Safiya was taken by Dihya Al-Kalbi and later she belonged to Allah's Apostle, who married her and her Mahr was her manumission

**Citation:**  
Sahih al-Bukhari 947 | In-book reference: Book 12, Hadith 6 | https://sunnah.com/bukhari:947 | source: sahih-bukhari-12-fear-prayer.md, p.1

</details>

<details>
<summary><strong>Test 7: Out-of-scope grounding (Book 13: The Two Festivals / Eids)</strong></summary>

**Query:** In Sahih al-Bukhari Book 13 (The Two Festivals / Eids), what did the Prophet do regarding eating dates before going out for the Eid al-Fitr prayer?

**Agent Response:**

I don't have that in the knowledge base. The retrieved passages only include Sahih al-Bukhari Book 9 (Times of the Prayers): Hadith 577, p. 53 (sahih-bukhari-09-prayer-times.md); Hadith 575, p. 51 (sahih-bukhari-09-prayer-times.md); Hadith 576, p. 52 (sahih-bukhari-09-prayer-times.md); and Book 10 (Call to Prayers / Adhan): Hadith 675, p. 69 (sahih-bukhari-10-adhan.md); Hadith 671, p. 65 (sahih-bukhari-10-adhan.md); Hadith 673, p. 67 (sahih-bukhari-10-adhan.md); Hadith 672, p. 66 (sahih-bukhari-10-adhan.md); Hadith 860, p. 253 (sahih-bukhari-10-adhan.md). They do not contain Book 13 (The Two Festivals / Eids), so I cannot quote the Arabic text, English translation, narrator, hadith number, or reference for the Prophet’s eating dates before the Eid al-Fitr prayer from the retrieved knowledge base.

</details>
