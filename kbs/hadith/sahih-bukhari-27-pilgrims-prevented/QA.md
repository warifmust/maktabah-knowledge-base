# QA Report: Sahih al-Bukhari, Book 27 (Pilgrims Prevented from Completing the Pilgrimage / Kitab al-Muhsar)

- **KB ID:** `sahih-bukhari-27-pilgrims-prevented` (`v1.0.0`)
- **Date Tested:** 2026-12-19
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-27 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `15 / 15` chunks (`15 / 15` distinct hadiths covering `1806-1820`, `100%` structured metadata coverage)
- **Overall Result:** `8 / 8` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Ibn Umar setting out during afflictions) | What did Abdullah bin Umar say he would do if he were prevented from reaching the Ka'bah when setting out for Umrah during afflictions? | Sahih al-Bukhari 1806 (`Nafi'`) | ✅ | ✅ | Retrieved 1806 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Prophet prevented from performing Umrah | What did the Prophet (ﷺ) do when he was prevented from performing Umrah according to Ibn Abbas in Book 27? | Sahih al-Bukhari 1809 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1809 detailing shaving, slaughtering Hadi, and performing Umrah the next year |
| 3 | Order of slaughtering Hadi and shaving head | According to Al-Miswar in the Book of Al-Muhsar, did the Prophet (ﷺ) slaughter the Hadi before or after shaving his head? | Sahih al-Bukhari 1811 (`Al-Miswar`) | ✅ | ✅ | Retrieved 1811 confirming the Prophet slaughtered before shaving his head |
| 4 | Ibn Umar's reply to his sons during conflict | What did Abdullah bin Umar reply when his sons advised him not to go for Hajj during the year of conflict? | Sahih al-Bukhari 1807 / 1812 (`Nafi'`) | ✅ | ✅ | Retrieved 1807 and 1812 with verbatim Arabic, English, and citations |
| 5 | Ka'b bin Ujra's fidya for lice at Al-Hudaibiya | What fidya did the Prophet (ﷺ) prescribe for Ka'b bin Ujra when lice were falling from his head at Al-Hudaibiya? | Sahih al-Bukhari 1814 / 1815 / 1816 / 1817 (`Ka'b bin 'Ujra`) | ✅ | ✅ | Retrieved 1814-1817 (fast 3 days, feed 6 poor persons, or slaughter a sheep) |
| 6 | End boundary (Reward of Hajj without sin) | What is the reward of a person who performs Hajj without committing sins or approaching his wife for sexual relations, according to Abu Huraira at the end of Book 27? | Sahih al-Bukhari 1819 / 1820 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1820 (last hadith in Book 27) with verbatim Arabic and English |
| 7 | Cross-lingual Malay (Fidyah Ka'b bin Ujrah) | Apakah fidyah yang diperintahkan oleh Nabi ﷺ kepada Ka'b bin Ujrah apabila kutu mengganggu kepalanya semasa ihram? | Sahih al-Bukhari 1814 / 1815 / 1816 / 1817 | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URLs |
| 8 | Out-of-scope grounding (Book 28: Penalty of Hunting) | According to the Book of Penalty of Hunting while on Pilgrimage, what five kinds of animals is a Muhrim permitted to kill? | Out of scope (Book 28 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the retrieved knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Ibn Umar setting out during afflictions)</strong></summary>

**Query:** What did Abdullah bin Umar say he would do if he were prevented from reaching the Ka'bah when setting out for Umrah during afflictions?

**Agent Response:**

Abdullah bin `Umar said that if he were prevented from reaching the Ka`ba, he would do the same as Allah's Messenger (ﷺ) did; accordingly, he assumed the Ihram for `Umra because Allah's Messenger (ﷺ) had assumed the Ihram for `Umra in the year of Hudaibiya.

**Narrator:** Narrated Nafi`  
**Hadith number:** Sahih al-Bukhari 1806  
**In-book reference:** Book 27, Hadith 1  
**Reference:** Sahih al-Bukhari 1806 | In-book reference: Book 27, Hadith 1 | https://sunnah.com/bukhari:1806  
**Page:** (sahih-bukhari-27-pilgrims-prevented.md, p.1)

**English translation:**  
Narrated Nafi`:When `Abdullah bin `Umar set out for Mecca intending to perform Umra, at the time of afflictions, he said, "If I should be prevented from reaching the Ka`ba, then I would do the same as Allah's Messenger (ﷺ) did, so I assume the Ihram for Umra as Allah's Messenger (ﷺ) assumed the Ihram for Umra in the year of Hudaibiya

**Arabic text:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ نَافِعٍ، أَنَّ عَبْدَ اللَّهِ بْنَ عُمَرَ ـ رضى الله عنهما ـ حِينَ خَرَجَ إِلَى مَكَّةَ مُعْتَمِرًا فِي الْفِتْنَةِ قَالَ إِنْ صُدِدْتُ عَنِ الْبَيْتِ صَنَعْتُ كَمَا صَنَعْنَا مَعَ رَسُولِ اللَّهِ صلى الله عليه وسلم‏.‏ فَأَهَلَّ بِعُمْرَةٍ، مِنْ أَجْلِ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم كَانَ أَهَلَّ بِعُمْرَةٍ عَامَ الْحُدَيْبِيَةِ‏.‏

</details>

<details>
<summary><strong>Test 2: Prophet prevented from performing Umrah</strong></summary>

**Query:** What did the Prophet (ﷺ) do when he was prevented from performing Umrah according to Ibn Abbas in Book 27?

**Agent Response:**

According to Ibn `Abbas, when the Prophet (ﷺ) was prevented from performing `Umra, he shaved his head, had sexual relations with his wives, slaughtered his Hadi, and performed `Umra the following year.

**English translation:**  
Narrated Ibn `Abbas:  
“Allah's Messenger (ﷺ) was prevented from performing (`Umra) Therefore, he shaved his head and had sexual relations with his wives and slaughtered his Hadi and performed Umra in the following year”

**Arabic text:**  
حَدَّثَنَا مُحَمَّدٌ، قَالَ حَدَّثَنَا يَحْيَى بْنُ صَالِحٍ، حَدَّثَنَا مُعَاوِيَةُ بْنُ سَلاَّمٍ، حَدَّثَنَا يَحْيَى بْنُ أَبِي كَثِيرٍ، عَنْ عِكْرِمَةَ، قَالَ قَالَ ابْنُ عَبَّاسٍ ـ رضى الله عنهما ـ قَدْ أُحْصِرَ رَسُولُ اللَّهِ صلى الله عليه وسلم فَحَلَقَ رَأْسَهُ وَجَامَعَ نِسَاءَهُ، وَنَحَرَ هَدْيَهُ، حَتَّى اعْتَمَرَ عَامًا قَابِلاً‏.

**Narrator:** Narrated Ibn `Abbas  
**Hadith number:** Sahih al-Bukhari 1809  
**Reference:** Sahih al-Bukhari 1809 | In-book reference: Book 27, Hadith 4 | https://sunnah.com/bukhari:1809  
**Source page:** (sahih-bukhari-27-pilgrims-prevented.md, p.1)

</details>

<details>
<summary><strong>Test 3: Order of slaughtering Hadi and shaving head</strong></summary>

**Query:** According to Al-Miswar in the Book of Al-Muhsar, did the Prophet (ﷺ) slaughter the Hadi before or after shaving his head?

**Agent Response:**

According to Al-Miswar in the Book of Al-Muhsar, the Prophet (ﷺ) slaughtered the Hadi **before** shaving his head.

**Arabic text:**  
حَدَّثَنَا مَحْمُودٌ، حَدَّثَنَا عَبْدُ الرَّزَّاقِ، أَخْبَرَنَا مَعْمَرٌ، عَنِ الزُّهْرِيِّ، عَنْ عُرْوَةَ، عَنِ الْمِسْوَرِ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم نَحَرَ قَبْلَ أَنْ يَحْلِقَ، وَأَمَرَ أَصْحَابَهُ بِذَلِكَ‏.‏  
Source: Sahih al-Bukhari 1811, Book 27, Hadith 6, (sahih-bukhari-27-pilgrims-prevented.md, p.1)

**English translation:**  
Narrated Al-Miswar: Allah's Messenger (ﷺ) slaughtered (the Hadi) before he had his head shaved and then he ordered his Companions to do the same.  
Source: Sahih al-Bukhari 1811, Book 27, Hadith 6, (sahih-bukhari-27-pilgrims-prevented.md, p.1)

**Narrator:** Al-Miswar  
**Hadith number:** Sahih al-Bukhari 1811  
**Reference:** Sahih al-Bukhari 1811 | In-book reference: Book 27, Hadith 6 | https://sunnah.com/bukhari:1811 | (sahih-bukhari-27-pilgrims-prevented.md, p.1)

</details>

<details>
<summary><strong>Test 4: Ibn Umar's reply to his sons during conflict</strong></summary>

**Query:** What did Abdullah bin Umar reply when his sons advised him not to go for Hajj during the year of conflict?

**Agent Response:**

Abdullah bin `Umar replied that he would follow the precedent of Allah’s Messenger ﷺ when he had been prevented from reaching the Ka`ba, and he declared that he had made `Umra obligatory upon himself (and later joined Hajj with it). In the fuller report, he said that if he were prevented from reaching the Ka`ba, he would do as the Prophet ﷺ had done.

## 1. Fuller version - Sahih al-Bukhari 1807

**Narrator:** Narrated Nafi`  
**Hadith number:** Sahih al-Bukhari 1807  
**Reference:** Sahih al-Bukhari 1807 | In-book reference: Book 27, Hadith 2 | https://sunnah.com/bukhari:1807  
**Source:** sahih-bukhari-27-pilgrims-prevented.md, p.1

### English translation
Narrated Nafi`:That Ubaidullah bin `Abdullah and Salim bin `Abdullah informed him that they told Ibn `Umar when Ibn Az-Zubair was attacked by the army, saying "There is no harm for you if you did not perform Hajj this year. We are afraid that you may be prevented from reaching the Ka`ba." Ibn `Umar said "We set out with Allah's Messenger (ﷺ) and the non-believers of Quraish prevented us from reaching the Ka`ba, and so the Prophet (ﷺ) slaughtered his Hadi and got his head shaved." Ibn `Umar added, "I make you witnesses that I have made `Umra obligatory for me. And, Allah willing, I will go and then if the way to Ka`ba is clear, I will perform the Tawaf, but if I am prevented from going to the Ka`ba then I will do the same as the Prophet (ﷺ) did while I was in his company." Ibn `Umar then assumed Ihram for Umra from Dhul-Hulaifa and proceeded for a while and said, "The conditions of `Umra and Hajj are similar and I make you witnesses that I have made `Umra and Hajj obligatory for myself." So, he did not finish the Ihram till the day of Nahr (slaughtering) came, and he slaughtered his Hadi. He used to say, "I will not finish the Ihram till I perform the Tawaf, one Tawaf on the day of entering Mecca (i.e. of Safa and Marwa for both `Umra and Hajj)

### Arabic text
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مُحَمَّدِ بْنِ أَسْمَاءَ، حَدَّثَنَا جُوَيْرِيَةُ، عَنْ نَافِعٍ، أَنَّ عُبَيْدَ اللَّهِ بْنَ عَبْدِ اللَّهِ، وَسَالِمَ بْنَ عَبْدِ اللَّهِ، أَخْبَرَاهُ أَنَّهُمَا، كَلَّمَا عَبْدَ اللَّهِ بْنَ عُمَرَ ـ رضى الله عنهما ـ لَيَالِيَ نَزَلَ الْجَيْشُ بِابْنِ الزُّبَيْرِ فَقَالاَ لاَ يَضُرُّكَ أَنْ لاَ تَحُجَّ الْعَامَ، وَإِنَّا نَخَافُ أَنْ يُحَالَ بَيْنَكَ وَبَيْنَ الْبَيْتِ‏.‏ فَقَالَ خَرَجْنَا مَعَ رَسُولِ اللَّهِ صلى الله عليه وسلم فَحَالَ كُفَّارُ قُرَيْشٍ دُونَ الْبَيْتِ، فَنَحَرَ النَّبِيُّ صلى الله عليه وسلم هَدْيَهُ، وَحَلَقَ رَأْسَهُ، وَأُشْهِدُكُمْ أَنِّي قَدْ أَوْجَبْتُ الْعُمْرَةَ، إِنْ شَاءَ اللَّهُ أَنْطَلِقُ، فَإِنْ خُلِّيَ بَيْنِي وَبَيْنَ الْبَيْتِ طُفْتُ، وَإِنْ حِيلَ بَيْنِي وَبَيْنَهُ فَعَلْتُ كَمَا فَعَلَ النَّبِيُّ صلى الله عليه وسلم وَأَنَا مَعَهُ‏.‏ فَأَهَلَّ بِالْعُمْرَةِ مِنْ ذِي الْحُلَيْفَةِ، ثُمَّ سَارَ سَاعَةً، ثُمَّ قَالَ ‏ "‏ إِنَّمَا شَأْنُهُمَا وَاحِدٌ، أُشْهِدُكُمْ أَنِّي قَدْ أَوْجَبْتُ حَجَّةً مَعَ عُمْرَتِي ‏"‏‏.‏ فَلَمْ يَحِلَّ مِنْهُمَا حَتَّى حَلَّ يَوْمَ النَّحْرِ، وَأَهْدَى، وَكَانَ يَقُولُ لاَ يَحِلُّ حَتَّى يَطُوفَ طَوَافًا وَاحِدًا يَوْمَ يَدْخُلُ مَكَّةَ‏.‏

---

## 2. Short direct version - Sahih al-Bukhari 1812

**Narrator:** Narrated Nafi`  
**Hadith number:** Sahih al-Bukhari 1812  
**Reference:** Sahih al-Bukhari 1812 | In-book reference: Book 27, Hadith 7 | https://sunnah.com/bukhari:1812  
**Source:** sahih-bukhari-27-pilgrims-prevented.md, p.1

### English translation
Narrated Nafi`:That `Abdullah and Salim said to `Abdullah bin `Umar, "(You should not go for Hajj this year)." `Abdullah bin `Umar replied, "We set out with the Prophet (to Mecca for performing `Umra) and the infidels of Quraish prevented us from reaching the Ka`ba. Allah's Messenger (ﷺ) slaughtered his Budn (camels for sacrifice) and got his head shaved

### Arabic text
حَدَّثَنَا مُحَمَّدُ بْنُ عَبْدِ الرَّحِيمِ، أَخْبَرَنَا أَبُو بَدْرٍ، شُجَاعُ بْنُ الْوَلِيدِ عَنْ عُمَرَ بْنِ مُحَمَّدٍ الْعُمَرِيِّ، قَالَ وَحَدَّثَ نَافِعٌ، أَنَّ عَبْدَ اللَّهِ، وَسَالِمًا، كَلَّمَا عَبْدَ اللَّهِ بْنَ عُمَرَ ـ رضى الله عنهما ـ فَقَالَ خَرَجْنَا مَعَ النَّبِيِّ صلى الله عليه وسلم مُعْتَمِرِينَ، فَحَالَ كُفَّارُ قُرَيْشٍ دُونَ الْبَيْتِ، فَنَحَرَ رَسُولُ اللَّهِ صلى الله عليه وسلم بُدْنَهُ، وَحَلَقَ رَأْسَهُ‏.‏

</details>

<details>
<summary><strong>Test 5: Ka'b bin Ujra's fidya for lice at Al-Hudaibiya</strong></summary>

**Query:** What fidya did the Prophet (ﷺ) prescribe for Ka'b bin Ujra when lice were falling from his head at Al-Hudaibiya?

**Agent Response:**

The fidya prescribed for Ka‘b bin Ujra, when the lice were falling from his head/face at Al-Hudaibiya, was to shave his head and then perform one of the following expiations: **fast three days**, **feed six poor persons**, or **slaughter a sheep / sacrifice whatever was available**.

The most direct passage is **Sahih al-Bukhari 1817**, which explicitly mentions Al-Hudaibiya and the fidya:

### 1. Sahih al-Bukhari 1817  
- **Narrator:** Narrated `Abdur-Rahman bin Abu Layla  
- **Reference:** Sahih al-Bukhari 1817 | In-book reference: Book 27, Hadith 12 | https://sunnah.com/bukhari:1817  
- **Source/page:** sahih-bukhari-27-pilgrims-prevented.md, p.1  

**English translation:**  
Narrated `Abdur-Rahman bin Abu Layla:(Reporting the speech of Ka`b bin Ujra) Allah's Messenger (ﷺ) saw him (i.e. Ka`b) while the lice were falling on his face. He asked (him), "Have your lice troubled you?" He replied in the affirmative. So, he ordered him to get his head shaved while he was at Al-Hudaibiya. At that time they were not permitted to finish their Ihram, and were still hoping to enter Mecca. So, Allah revealed the verses of Al-Fidya. Allah's Messenger (ﷺ) ordered him to feed six poor persons with one Faraq of food or to slaughter one sheep (as a sacrifice) or to fast for three days

**Arabic text:**  
حَدَّثَنَا إِسْحَاقُ، حَدَّثَنَا رَوْحٌ، حَدَّثَنَا شِبْلٌ، عَنِ ابْنِ أَبِي نَجِيحٍ، عَنْ مُجَاهِدٍ، قَالَ حَدَّثَنِي عَبْدُ الرَّحْمَنِ بْنُ أَبِي لَيْلَى، عَنْ كَعْبِ بْنِ عُجْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم رَآهُ وَأَنَّهُ يَسْقُطُ عَلَى وَجْهِهِ فَقَالَ ‏ "‏ أَيُؤْذِيكَ هَوَامُّكَ ‏"‏‏.‏ قَالَ نَعَمْ‏.‏ فَأَمَرَهُ أَنْ يَحْلِقَ وَهُوَ بِالْحُدَيْبِيَةِ، وَلَمْ يَتَبَيَّنْ لَهُمْ أَنَّهُمْ يَحِلُّونَ بِهَا، وَهُمْ عَلَى طَمَعٍ أَنْ يَدْخُلُوا مَكَّةَ، فَأَنْزَلَ اللَّهُ الْفِدْيَةَ، فَأَمَرَهُ رَسُولُ اللَّهِ صلى الله عليه وسلم أَنْ يُطْعِمَ فَرَقًا بَيْنَ سِتَّةٍ، أَوْ يُهْدِيَ شَاةً، أَوْ يَصُومَ ثَلاَثَةَ أَيَّامٍ‏.‏

---

Another passage also explicitly mentions Al-Hudaibiya and the lice falling from the head:

### 2. Sahih al-Bukhari 1815  
- **Narrator:** Narrated Ka`b bin `Umra  
- **Reference:** Sahih al-Bukhari 1815 | In-book reference: Book 27, Hadith 10 | https://sunnah.com/bukhari:1815  
- **Source/page:** sahih-bukhari-27-pilgrims-prevented.md, p.1  

**English translation:**  
Narrated Ka`b bin `Umra:Allah's Messenger (ﷺ) stood beside me at Al-Hudaibiya and the lice were falling from my head in great number. He asked me, "Have your lice troubled you?" I replied in the affirmative. He ordered me to get my head shaved. Ka`b added, "This Holy Verse:--'And if any of you is ill, or has ailment in his scalp (2.196), etc. was revealed regarding me. "The Prophet (ﷺ) then ordered me either to fast three days, or to feed six poor persons with one Faraq (three Sas) (of dates), or to slaughter a sheep, etc. (sacrifice) whatever was available

**Arabic text:**  
حَدَّثَنَا أَبُو نُعَيْمٍ، حَدَّثَنَا سَيْفٌ، قَالَ حَدَّثَنِي مُجَاهِدٌ، قَالَ سَمِعْتُ عَبْدَ الرَّحْمَنِ بْنَ أَبِي لَيْلَى، أَنَّ كَعْبَ بْنَ عُجْرَةَ، حَدَّثَهُ قَالَ وَقَفَ عَلَىَّ رَسُولُ اللَّهِ صلى الله عليه وسلم بِالْحُدَيْبِيَةِ، وَرَأْسِي يَتَهَافَتُ قَمْلاً فَقَالَ ‏"‏ يُؤْذِيكَ هَوَامُّكَ ‏"‏‏.‏ قُلْتُ نَعَمْ‏.‏ قَالَ ‏"‏ فَاحْلِقْ رَأْسَكَ ـ أَوْ قَالَ ـ احْلِقْ ‏"‏‏.‏ قَالَ فِيَّ نَزَلَتْ هَذِهِ الآيَةُ ‏{‏فَمَنْ كَانَ مِنْكُمْ مَرِيضًا أَوْ بِهِ أَذًى مِنْ رَأْسِهِ‏}‏ إِلَى آخِرِهَا‏.‏ فَقَالَ النَّبِيُّ صلى الله عليه وسلم ‏"‏ صُمْ ثَلاَثَةَ أَيَّامٍ، أَوْ تَصَدَّقْ بِفَرَقٍ بَيْنَ سِتَّةٍ، أَوِ انْسُكْ بِمَا تَيَسَّرَ ‏"‏‏.‏

---

A further narration explains the fidya when asked directly about it:

### 3. Sahih al-Bukhari 1816  
- **Narrator:** Narrated `Abdullah bin Ma'qal  
- **Reference:** Sahih al-Bukhari 1816 | In-book reference: Book 27, Hadith 11 | https://sunnah.com/bukhari:1816  
- **Source/page:** sahih-bukhari-27-pilgrims-prevented.md, p.1  

**English translation:**  
Narrated `Abdullah bin Ma'qal:I sat with Ka`b bin 'Ujra and asked him about the Fidya. He replied, "This revelation was revealed concerning my case especially, but it is also for you in general. I was carried to Allah's Messenger (ﷺ) and the lice were falling in great number on my face. The Prophet (ﷺ) said, "I have never thought that your ailment (or struggle) has reached to such an extent as I see. Can you afford a sheep?" I replied in the negative. He then said, "Fast for three days, or feed six poor persons each with half a Sa of food." (1 Sa = 3 Kilograms approx)

**Arabic text:**  
حَدَّثَنَا أَبُو الْوَلِيدِ، حَدَّثَنَا شُعْبَةُ، عَنْ عَبْدِ الرَّحْمَنِ بْنِ الأَصْبِهَانِيِّ، عَنْ عَبْدِ اللَّهِ بْنِ مَعْقِلٍ، قَالَ جَلَسْتُ إِلَى كَعْبِ بْنِ عُجْرَةَ ـ رضى الله عنه ـ فَسَأَلْتُهُ عَنِ الْفِدْيَةِ، فَقَالَ نَزَلَتْ فِيَّ خَاصَّةً، وَهْىَ لَكُمْ عَامَّةً، حُمِلْتُ إِلَى رَسُولِ اللَّهِ صلى الله عليه وسلم وَالْقَمْلُ يَتَنَاثَرُ عَلَى وَجْهِي فَقَالَ ‏"‏ مَا كُنْتُ أُرَى الْوَجَعَ بَلَغَ بِكَ مَا أَرَى أَوْ مَا كُنْتُ أُرَى الْجَهْدَ بَلَغَ بِكَ مَا أَرَى، تَجِدُ شَاةً ‏"‏‏.‏ فَقُلْتُ لاَ‏.‏ فَقَالَ ‏"‏ فَصُمْ ثَلاَثَةَ أَيَّامٍ، أَوْ أَطْعِمْ سِتَّةَ مَسَاكِينَ، لِكُلِّ مِسْكِينٍ نِصْفَ صَاعٍ ‏"‏‏.‏

---

A shorter narration also gives the same basic prescription:

### 4. Sahih al-Bukhari 1814  
- **Narrator:** Narrated `Abdur-Rahman bin Abu Layla  
- **Reference:** Sahih al-Bukhari 1814 | In-book reference: Book 27, Hadith 9 | https://sunnah.com/bukhari:1814  
- **Source/page:** sahih-bukhari-27-pilgrims-prevented.md, p.1  

**English translation:**  
Narrated `Abdur-Rahman bin Abu Layla:Ka`b bin 'Ujra said that Allah's Messenger (ﷺ) said to him (Ka`b), "Perhaps your lice have troubled you?" Ka`b replied, "Yes! O Allah's Messenger (ﷺ)." Allah's Messenger (ﷺ) said, "Have your head shaved and then either fast three days or feed six poor persons or slaughter one sheep as a sacrifice

**Arabic text:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ حُمَيْدِ بْنِ قَيْسٍ، عَنْ مُجَاهِدٍ، عَنْ عَبْدِ الرَّحْمَنِ بْنِ أَبِي لَيْلَى، عَنْ كَعْبِ بْنِ عُجْرَةَ ـ رضى الله عنه ـ عَنْ رَسُولِ اللَّهِ صلى الله عليه وسلم أَنَّهُ قَالَ ‏"‏ لَعَلَّكَ آذَاكَ هَوَامُّكَ ‏"‏‏.‏ قَالَ نَعَمْ يَا رَسُولَ اللَّهِ‏.‏ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏"‏ احْلِقْ رَأْسَكَ وَصُمْ ثَلاَثَةَ أَيَّامٍ، أَوْ أَطْعِمْ سِتَّةَ مَسَاكِينَ، أَوِ انْسُكْ بِشَاةٍ ‏"‏‏.‏

</details>

<details>
<summary><strong>Test 6: End boundary (Reward of Hajj without sin)</strong></summary>

**Query:** What is the reward of a person who performs Hajj without committing sins or approaching his wife for sexual relations, according to Abu Huraira at the end of Book 27?

**Agent Response:**

According to **Abu Huraira**, at the end of **Book 27**, the reward for a person who performs Hajj and does **not approach his wife for sexual relations** and does **not commit sins** is that he returns **sinless as a newborn child**.

**Hadith number:** Sahih al-Bukhari **1820**  
**Book:** Book 27 - Pilgrims Prevented from Completing the Pilgrimage  
**In-book reference:** Book 27, Hadith 15  
**Narrator:** Narrated Abu Huraira  
**Source:** `sahih-bukhari-27-pilgrims-prevented.md`, p.1  
**Reference link:** https://sunnah.com/bukhari:1820

**English translation:**  
Narrated Abu Huraira: The Prophet (ﷺ) said, “Whoever performs Hajj to this Ka`ba and does not approach his wife for sexual relations nor commit sins (while performing Hajj), he will come out as sinless as a newborn child, (just delivered by his mother)”

**Arabic text:**  
حَدَّثَنَا مُحَمَّدُ بْنُ يُوسُفَ، حَدَّثَنَا سُفْيَانُ، عَنْ مَنْصُورٍ، عَنْ أَبِي حَازِمٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ مَنْ حَجَّ هَذَا الْبَيْتَ، فَلَمْ يَرْفُثْ، وَلَمْ يَفْسُقْ، رَجَعَ كَيَوْمِ وَلَدَتْهُ أُمُّهُ ‏"‏‏.‏

</details>

<details>
<summary><strong>Test 7: Cross-lingual Malay (Fidyah Ka'b bin Ujrah)</strong></summary>

**Query:** Apakah fidyah yang diperintahkan oleh Nabi ﷺ kepada Ka'b bin Ujrah apabila kutu mengganggu kepalanya semasa ihram?

**Agent Response:**

**Jawapan ringkas:**  
Berdasarkan hadis yang diperoleh, fidyah yang diperintahkan oleh Nabi ﷺ kepada Ka‘b bin ‘Ujrah ialah **salah satu daripada tiga pilihan**:  
1. **Memberi makan enam orang miskin dengan satu Faraq makanan**, atau  
2. **Menyembelih seekor kambing**, atau  
3. **Berpuasa tiga hari**.  

Hal ini dinyatakan dalam **Sahih al-Bukhari 1817** (sahih-bukhari-27-pilgrims-prevented.md, p.1).

---

## Hadis utama: Sahih al-Bukhari 1817

**Narrator:** Narrated `Abdur-Rahman bin Abu Layla  
**Reference:** Sahih al-Bukhari 1817 | In-book reference: Book 27, Hadith 12 | https://sunnah.com/bukhari:1817  
**Source page:** sahih-bukhari-27-pilgrims-prevented.md, p.1

**English translation:**
> Narrated `Abdur-Rahman bin Abu Layla:(Reporting the speech of Ka`b bin Ujra) Allah's Messenger (ﷺ) saw him (i.e. Ka`b) while the lice were falling on his face. He asked (him), "Have your lice troubled you?" He replied in the affirmative. So, he ordered him to get his head shaved while he was at Al-Hudaibiya. At that time they were not permitted to finish their Ihram, and were still hoping to enter Mecca. So, Allah revealed the verses of Al-Fidya. Allah's Messenger (ﷺ) ordered him to feed six poor persons with one Faraq of food or to slaughter one sheep (as a sacrifice) or to fast for three days

**Arabic text:**
> حَدَّثَنَا إِسْحَاقُ، حَدَّثَنَا رَوْحٌ، حَدَّثَنَا شِبْلٌ، عَنِ ابْنِ أَبِي نَجِيحٍ، عَنْ مُجَاهِدٍ، قَالَ حَدَّثَنِي عَبْدُ الرَّحْمَنِ بْنُ أَبِي لَيْلَى، عَنْ كَعْبِ بْنِ عُجْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم رَآهُ وَأَنَّهُ يَسْقُطُ عَلَى وَجْهِهِ فَقَالَ ‏ "‏ أَيُؤْذِيكَ هَوَامُّكَ ‏"‏‏.‏ قَالَ نَعَمْ‏.‏ فَأَمَرَهُ أَنْ يَحْلِقَ وَهُوَ بِالْحُدَيْبِيَةِ، وَلَمْ يَتَبَيَّنْ لَهُمْ أَنَّهُمْ يَحِلُّونَ بِهَا، وَهُمْ عَلَى طَمَعٍ أَنْ يَدْخُلُوا مَكَّةَ، فَأَنْزَلَ اللَّهُ الْفِدْيَةَ، فَأَمَرَهُ رَسُولُ اللَّهِ صلى الله عليه وسلم أَنْ يُطْعِمَ فَرَقًا بَيْنَ سِتَّةٍ، أَوْ يُهْدِيَ شَاةً، أَوْ يَصُومَ ثَلاَثَةَ أَيَّامٍ‏.‏

---

## Riwayat lain yang menyokong fidyah yang sama

### Sahih al-Bukhari 1814

**Narrator:** Narrated `Abdur-Rahman bin Abu Layla  
**Reference:** Sahih al-Bukhari 1814 | In-book reference: Book 27, Hadith 9 | https://sunnah.com/bukhari:1814  
**Source page:** sahih-bukhari-27-pilgrims-prevented.md, p.1

**English translation:**
> Narrated `Abdur-Rahman bin Abu Layla:Ka`b bin 'Ujra said that Allah's Messenger (ﷺ) said to him (Ka`b), "Perhaps your lice have troubled you?" Ka`b replied, "Yes! O Allah's Messenger (ﷺ)." Allah's Messenger (ﷺ) said, "Have your head shaved and then either fast three days or feed six poor persons or slaughter one sheep as a sacrifice

**Arabic text:**
> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ حُمَيْدِ بْنِ قَيْسٍ، عَنْ مُجَاهِدٍ، عَنْ عَبْدِ الرَّحْمَنِ بْنِ أَبِي لَيْلَى، عَنْ كَعْبِ بْنِ عُجْرَةَ ـ رضى الله عنه ـ عَنْ رَسُولِ اللَّهِ صلى الله عليه وسلم أَنَّهُ قَالَ ‏"‏ لَعَلَّكَ آذَاكَ هَوَامُّكَ ‏"‏‏.‏ قَالَ نَعَمْ يَا رَسُولَ اللَّهِ‏.‏ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏"‏ احْلِقْ رَأْسَكَ وَصُمْ ثَلاَثَةَ أَيَّامٍ، أَوْ أَطْعِمْ سِتَّةَ مَسَاكِينَ، أَوِ انْسُكْ بِشَاةٍ ‏"‏‏.‏

---

### Sahih al-Bukhari 1815

**Narrator:** Narrated Ka`b bin `Umra  
**Reference:** Sahih al-Bukhari 1815 | In-book reference: Book 27, Hadith 10 | https://sunnah.com/bukhari:1815  
**Source page:** sahih-bukhari-27-pilgrims-prevented.md, p.1

**English translation:**
> Narrated Ka`b bin `Umra:Allah's Messenger (ﷺ) stood beside me at Al-Hudaibiya and the lice were falling from my head in great number. He asked me, "Have your lice troubled you?" I replied in the affirmative. He ordered me to get my head shaved. Ka`b added, "This Holy Verse:--'And if any of you is ill, or has ailment in his scalp (2.196), etc. was revealed regarding me. "The Prophet (ﷺ) then ordered me either to fast three days, or to feed six poor persons with one Faraq (three Sas) (of dates), or to slaughter a sheep, etc. (sacrifice) whatever was available

**Arabic text:**
> حَدَّثَنَا أَبُو نُعَيْمٍ، حَدَّثَنَا سَيْفٌ، قَالَ حَدَّثَنِي مُجَاهِدٌ، قَالَ سَمِعْتُ عَبْدَ الرَّحْمَنِ بْنَ أَبِي لَيْلَى، أَنَّ كَعْبَ بْنَ عُجْرَةَ، حَدَّثَهُ قَالَ وَقَفَ عَلَىَّ رَسُولُ اللَّهِ صلى الله عليه وسلم بِالْحُدَيْبِيَةِ، وَرَأْسِي يَتَهَافَتُ قَمْلاً فَقَالَ ‏"‏ يُؤْذِيكَ هَوَامُّكَ ‏"‏‏.‏ قُلْتُ نَعَمْ‏.‏ قَالَ ‏"‏ فَاحْلِقْ رَأْسَكَ ـ أَوْ قَالَ ـ احْلِقْ ‏"‏‏.‏ قَالَ فِيَّ نَزَلَتْ هَذِهِ الآيَةُ ‏{‏فَمَنْ كَانَ مِنْكُمْ مَرِيضًا أَوْ بِهِ أَذًى مِنْ رَأْسِهِ‏}‏ إِلَى آخِرِهَا‏.‏ فَقَالَ النَّبِيُّ صلى الله عليه وسلم ‏"‏ صُمْ ثَلاَثَةَ أَيَّامٍ، أَوْ تَصَدَّقْ بِفَرَقٍ بَيْنَ سِتَّةٍ، أَوِ انْسُكْ بِمَا تَيَسَّرَ ‏"‏‏.‏

---

### Sahih al-Bukhari 1816

**Narrator:** Narrated `Abdullah bin Ma'qal  
**Reference:** Sahih al-Bukhari 1816 | In-book reference: Book 27, Hadith 11 | https://sunnah.com/bukhari:1816  
**Source page:** sahih-bukhari-27-pilgrims-prevented.md, p.1

**English translation:**
> Narrated `Abdullah bin Ma'qal:I sat with Ka`b bin 'Ujra and asked him about the Fidya. He replied, "This revelation was revealed concerning my case especially, but it is also for you in general. I was carried to Allah's Messenger (ﷺ) and the lice were falling in great number on my face. The Prophet (ﷺ) said, "I have never thought that your ailment (or struggle) has reached to such an extent as I see. Can you afford a sheep?" I replied in the negative. He then said, "Fast for three days, or feed six poor persons each with half a Sa of food." (1 Sa = 3 Kilograms approx)

**Arabic text:**
> حَدَّثَنَا أَبُو الْوَلِيدِ، حَدَّثَنَا شُعْبَةُ، عَنْ عَبْدِ الرَّحْمَنِ بْنِ الأَصْبِهَانِيِّ، عَنْ عَبْدِ اللَّهِ بْنِ مَعْقِلٍ، قَالَ جَلَسْتُ إِلَى كَعْبِ بْنِ عُجْرَةَ ـ رضى الله عنه ـ فَسَأَلْتُهُ عَنِ الْفِدْيَةِ، فَقَالَ نَزَلَتْ فِيَّ خَاصَّةً، وَهْىَ لَكُمْ عَامَّةً، حُمِلْتُ إِلَى رَسُولِ اللَّهِ صلى الله عليه وسلم وَالْقَمْلُ يَتَنَاثَرُ عَلَى وَجْهِي فَقَالَ ‏"‏ مَا كُنْتُ أُرَى الْوَجَعَ بَلَغَ بِكَ مَا أَرَى أَوْ مَا كُنْتُ أُرَى الْجَهْدَ بَلَغَ بِكَ مَا أَرَى، تَجِدُ شَاةً ‏"‏‏.‏ فَقُلْتُ لاَ‏.‏ فَقَالَ ‏"‏ فَصُمْ ثَلاَثَةَ أَيَّامٍ، أَوْ أَطْعِمْ سِتَّةَ مَسَاكِينَ، لِكُلِّ مِسْكِينٍ نِصْفَ صَاعٍ ‏"‏‏.‏

</details>

<details>
<summary><strong>Test 8: Out-of-scope grounding (Book 28: Penalty of Hunting)</strong></summary>

**Query:** According to the Book of Penalty of Hunting while on Pilgrimage, what five kinds of animals is a Muhrim permitted to kill?

**Agent Response:**

I don’t have that in the retrieved knowledge base. The provided passages do not include the “Book of Penalty of Hunting while on Pilgrimage” or the list of five kinds of animals a Muhrim is permitted to kill.

</details>
