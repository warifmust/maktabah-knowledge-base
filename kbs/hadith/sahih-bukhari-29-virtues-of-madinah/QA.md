# QA Report: Sahih al-Bukhari, Book 29 (Virtues of Madinah / Kitab Fada'il al-Madinah)

- **KB ID:** `sahih-bukhari-29-virtues-of-madinah` (`v1.0.0`)
- **Date Tested:** 2026-12-19
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-29 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `24 / 24` chunks (`24 / 24` distinct hadiths covering `1867-1890`, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Madinah is a sanctuary) | What did the Prophet (ﷺ) say about Madinah being a sanctuary, cutting its trees, and innovating heresy in it according to Anas? | Sahih al-Bukhari 1867 (`Anas`) | ✅ | ✅ | Retrieved 1867 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Yathrib / Madinah expels evil like a furnace | What did the Prophet (ﷺ) say about the town called Yathrib (Madinah) and how it expels evil people like a furnace removes impurities of iron? | Sahih al-Bukhari 1871 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1871 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 3 | Belief (Iman) returns to Madinah like a snake | What simile did the Prophet (ﷺ) use to describe how Belief (Iman) returns to Madinah? | Sahih al-Bukhari 1876 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1876 with exact simile, Arabic, English, and citation |
| 4 | Angels guarding Madinah against plague & Dajjal | What did the Prophet (ﷺ) say about angels guarding the entrances of Madinah against plague and Ad-Dajjal? | Sahih al-Bukhari 1880 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1880 with verbatim Arabic, English, and Sunnah.com URL |
| 5 | Bedouin with fever asking to cancel his pledge | What happened when a bedouin who gave the pledge of allegiance came back with fever asking to cancel his pledge, and what did the Prophet (ﷺ) say about Madinah? | Sahih al-Bukhari 1883 (`Jabir`) | ✅ | ✅ | Retrieved 1883 with Prophet's 3 refusals and Madinah furnace analogy |
| 6 | Dua for double blessings on Madinah | What supplication did the Prophet (ﷺ) make for Madinah in comparison to Makkah according to Anas? | Sahih al-Bukhari 1885 (`Anas`) | ✅ | ✅ | Retrieved 1885 with verbatim Arabic dua, English, and citation |
| 7 | Garden from Paradise between house and pulpit | What did the Prophet (ﷺ) say lies between his house and his pulpit according to Abu Huraira in Book 29? | Sahih al-Bukhari 1888 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1888 with verbatim Arabic, English, and Sunnah.com URL |
| 8 | End boundary (Umar's supplication in Madinah) | In Sahih al-Bukhari Book 29 (Virtues of Madinah), what supplication did Umar bin Al-Khattab make in Hadith 1890 narrated by Zaid bin Aslam from his father? | Sahih al-Bukhari 1890 (`Zaid bin Aslam`) | ✅ | ✅ | Retrieved 1890 (last hadith in Book 29) with verbatim Arabic and English |
| 9 | Cross-lingual Malay (Taun & Dajjal tidak masuk Madinah) | Menurut Kitab Fada'il al-Madinah (Book 29) dalam Sahih al-Bukhari, mengapakah wabak taun dan Dajjal tidak dapat memasuki Madinah? | Sahih al-Bukhari 1879 / 1880 / 1881 / 1882 | ✅ | ✅ | Answered accurately in Malay citing 1879-1882 with verbatim Arabic and URLs |
| 10 | Out-of-scope grounding (Book 30: Fasting) | According to the Book of Fasting (Book 30), what is the name of the gate in Paradise through which only those who fast will enter? | Out of scope (Book 30 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Madinah is a sanctuary)</strong></summary>

**Query:** What did the Prophet (ﷺ) say about Madinah being a sanctuary, cutting its trees, and innovating heresy in it according to Anas?

**Agent Response:**

According to Anas, the Prophet (ﷺ) said that Madinah is a sanctuary, its trees should not be cut, and no heresy/sin should be innovated or committed in it; whoever does so incurs the curse of Allah, the angels, and all people.

**Exact Arabic text:**  
حَدَّثَنَا أَبُو النُّعْمَانِ، حَدَّثَنَا ثَابِتُ بْنُ يَزِيدَ، حَدَّثَنَا عَاصِمٌ أَبُو عَبْدِ الرَّحْمَنِ الأَحْوَلُ، عَنْ أَنَسٍ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ الْمَدِينَةُ حَرَمٌ، مِنْ كَذَا إِلَى كَذَا، لاَ يُقْطَعُ شَجَرُهَا، وَلاَ يُحْدَثُ فِيهَا حَدَثٌ، مَنْ أَحْدَثَ حَدَثًا فَعَلَيْهِ لَعْنَةُ اللَّهِ وَالْمَلاَئِكَةِ وَالنَّاسِ أَجْمَعِينَ ‏"‏‏.‏

**English translation:**  
Narrated Anas: The Prophet (ﷺ) said, "Medina is a sanctuary from that place to that. Its trees should not be cut and no heresy should be innovated nor any sin should be committed in it, and whoever innovates in it an heresy or commits sins (bad deeds), then he will incur the curse of Allah, the angels, and all the people." (See Hadith No. 409, Vol)

**Narrator:** Narrated Anas  
**Hadith number:** Sahih al-Bukhari 1867  
**Reference:** Sahih al-Bukhari 1867 | In-book reference: Book 29, Hadith 1 | https://sunnah.com/bukhari:1867  
**Source page:** (sahih-bukhari-29-virtues-of-madinah.md, p.1)

</details>

<details>
<summary><strong>Test 2: Yathrib / Madinah expels evil like a furnace</strong></summary>

**Query:** What did the Prophet (ﷺ) say about the town called Yathrib (Madinah) and how it expels evil people like a furnace removes impurities of iron?

**Agent Response:**

According to the retrieved passage, the Prophet (ﷺ) said that he was ordered to migrate to a town called Yathrib, which is Medina, and that it expels bad people as a furnace removes the impurities of iron.

**Sahih al-Bukhari 1871**  
**Book:** 29 - Virtues of Madinah (كتاب فضائل المدينة)  
**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 1871 | In-book reference: Book 29, Hadith 5 | https://sunnah.com/bukhari:1871  
**Source page:** (sahih-bukhari-29-virtues-of-madinah.md, p.1)

**English translation:**  
Narrated Abu Huraira:Allah's Messenger (ﷺ) said, "I was ordered to migrate to a town which will swallow (conquer) other towns and is called Yathrib and that is Medina, and it turns out (bad) persons as a furnace removes the impurities of iron

**Exact Arabic text:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ يَحْيَى بْنِ سَعِيدٍ، قَالَ سَمِعْتُ أَبَا الْحُبَابِ، سَعِيدَ بْنَ يَسَارٍ يَقُولُ سَمِعْتُ أَبَا هُرَيْرَةَ ـ رضى الله عنه ـ يَقُولُ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم‏.‏ ‏ "‏ أُمِرْتُ بِقَرْيَةٍ تَأْكُلُ الْقُرَى يَقُولُونَ يَثْرِبُ‏.‏ وَهْىَ الْمَدِينَةُ، تَنْفِي النَّاسَ كَمَا يَنْفِي الْكِيرُ خَبَثَ الْحَدِيدِ ‏"‏‏.‏

</details>

<details>
<summary><strong>Test 3: Belief (Iman) returns to Madinah like a snake</strong></summary>

**Query:** What simile did the Prophet (ﷺ) use to describe how Belief (Iman) returns to Madinah?

**Agent Response:**

The Prophet (ﷺ) described Belief (Iman) returning to Madinah with the simile of a snake returning to its hole.

**Exact Arabic text:**  
حَدَّثَنَا إِبْرَاهِيمُ بْنُ الْمُنْذِرِ، حَدَّثَنَا أَنَسُ بْنُ عِيَاضٍ، قَالَ حَدَّثَنِي عُبَيْدُ اللَّهِ، عَنْ خُبَيْبِ بْنِ عَبْدِ الرَّحْمَنِ، عَنْ حَفْصِ بْنِ عَاصِمٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ " إِنَّ الإِيمَانَ لَيَأْرِزُ إِلَى الْمَدِينَةِ كَمَا تَأْرِزُ الْحَيَّةُ إِلَى جُحْرِهَا ‏"‏‏.‏

**English translation:**  
Narrated Abu Huraira: Allah's Messenger (ﷺ) said, "Verily, Belief returns and goes back to Medina as a snake returns and goes back to its hole (when in danger)"

**Narrator:** Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1876  
**Reference:** Book 29, Hadith 10 | https://sunnah.com/bukhari:1876  
**Source/page:** sahih-bukhari-29-virtues-of-madinah.md, p.1

</details>

<details>
<summary><strong>Test 4: Angels guarding Madinah against plague & Dajjal</strong></summary>

**Query:** What did the Prophet (ﷺ) say about angels guarding the entrances of Madinah against plague and Ad-Dajjal?

**Agent Response:**

According to the retrieved passage, the Prophet (ﷺ) said that angels guard the entrances/roads of Madinah, and plague and Ad-Dajjal cannot enter it.

**Sahih al-Bukhari 1880 - Book 29: Virtues of Madinah**  
**Narrator:** Abu Huraira  
**Reference:** Sahih al-Bukhari 1880 | In-book reference: Book 29, Hadith 14 | https://sunnah.com/bukhari:1880  
**Source/page:** sahih-bukhari-29-virtues-of-madinah.md, p.1

**Arabic text:**  
حَدَّثَنَا إِسْمَاعِيلُ، قَالَ حَدَّثَنِي مَالِكٌ، عَنْ نُعَيْمِ بْنِ عَبْدِ اللَّهِ الْمُجْمِرِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم‏.‏ ‏ "‏ عَلَى أَنْقَابِ الْمَدِينَةِ مَلاَئِكَةٌ، لاَ يَدْخُلُهَا الطَّاعُونُ وَلاَ الدَّجَّالُ ‏"‏‏.‏

**English translation:**  
Narrated Abu Huraira: Allah's Messenger (ﷺ) said, "There are angels guarding the entrances (or roads) of Medina, neither plague nor Ad-Dajjal will be able to enter it."

</details>

<details>
<summary><strong>Test 5: Bedouin with fever asking to cancel his pledge</strong></summary>

**Query:** What happened when a bedouin who gave the pledge of allegiance came back with fever asking to cancel his pledge, and what did the Prophet (ﷺ) say about Madinah?

**Agent Response:**

When the bedouin came back with fever and asked the Prophet (ﷺ) to cancel his pledge, the Prophet (ﷺ) refused his request three times and said that Madinah is like a furnace: it expels its impurities and selects the good and makes them perfect.

Source and citation for these facts:
- Sahih al-Bukhari 1883 | In-book reference: Book 29, Hadith 17 | https://sunnah.com/bukhari:1883 | (sahih-bukhari-29-virtues-of-madinah.md, p.1)

Narrator:
- Narrated Jabir (Sahih al-Bukhari 1883 | In-book reference: Book 29, Hadith 17 | p.1)

Exact Arabic text:
حَدَّثَنَا عَمْرُو بْنُ عَبَّاسٍ، حَدَّثَنَا عَبْدُ الرَّحْمَنِ، حَدَّثَنَا سُفْيَانُ، عَنْ مُحَمَّدِ بْنِ الْمُنْكَدِرِ، عَنْ جَابِرٍ ـ رضى الله عنه ـ جَاءَ أَعْرَابِيٌّ النَّبِيَّ صلى الله عليه وسلم فَبَايَعَهُ عَلَى الإِسْلاَمِ، فَجَاءَ مِنَ الْغَدِ مَحْمُومًا، فَقَالَ أَقِلْنِي، فَأَبَى ثَلاَثَ مِرَارٍ، فَقَالَ ‏"‏ الْمَدِينَةُ كَالْكِيرِ، تَنْفِي خَبَثَهَا، وَيَنْصَعُ طَيِّبُهَا ‏"‏‏.‏

Exact English translation:
Narrated Jabir:
A bedouin came to the Prophet (ﷺ) and gave a pledge of allegiance for embracing Islam. The next day he came with fever and said (to the Prophet (ﷺ) ), "Please cancel my pledge (of embracing Islam and of emigrating to Medina)." The Prophet (ﷺ) refused (that request) three times and said, "Medina is like a furnace, it expels out the impurities (bad persons) and selects the good ones and makes them perfect"

</details>

<details>
<summary><strong>Test 6: Dua for double blessings on Madinah</strong></summary>

**Query:** What supplication did the Prophet (ﷺ) make for Madinah in comparison to Makkah according to Anas?

**Agent Response:**

According to the hadith narrated by Anas, the Prophet (ﷺ) made this supplication for Madinah in comparison to Makkah:

**Arabic:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مُحَمَّدٍ، حَدَّثَنَا وَهْبُ بْنُ جَرِيرٍ، حَدَّثَنَا أَبِي، سَمِعْتُ يُونُسَ، عَنِ ابْنِ شِهَابٍ، عَنْ أَنَسٍ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ اللَّهُمَّ اجْعَلْ بِالْمَدِينَةِ ضِعْفَىْ مَا جَعَلْتَ بِمَكَّةَ مِنَ الْبَرَكَةِ ‏"‏‏.‏ تَابَعَهُ عُثْمَانُ بْنُ عُمَرَ عَنْ يُونُسَ‏.‏

**English translation:**  
Narrated Anas: The Prophet (ﷺ) said, "O Allah! Bestow on Medina twice the blessings You bestowed on Mecca"

**Narrator:** Anas  
**Hadith number:** Sahih al-Bukhari 1885  
**In-book reference:** Book 29, Hadith 19  
**Source:** Sahih al-Bukhari 1885 | https://sunnah.com/bukhari:1885  
**Page:** sahih-bukhari-29-virtues-of-madinah.md, p.1

</details>

<details>
<summary><strong>Test 7: Garden from Paradise between house and pulpit</strong></summary>

**Query:** What did the Prophet (ﷺ) say lies between his house and his pulpit according to Abu Huraira in Book 29?

**Agent Response:**

According to Abu Huraira in Book 29, the Prophet (ﷺ) said:

**Arabic:**  
حَدَّثَنَا مُسَدَّدٌ، عَنْ يَحْيَى، عَنْ عُبَيْدِ اللَّهِ بْنِ عُمَرَ، قَالَ حَدَّثَنِي خُبَيْبُ بْنُ عَبْدِ الرَّحْمَنِ، عَنْ حَفْصِ بْنِ عَاصِمٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ مَا بَيْنَ بَيْتِي وَمِنْبَرِي رَوْضَةٌ مِنْ رِيَاضِ الْجَنَّةِ، وَمِنْبَرِي عَلَى حَوْضِي ‏"‏‏.‏

**English translation:**  
Narrated Abu Huraira: The Prophet (ﷺ) said, "There is a garden from the gardens of Paradise between my house and my pulpit, and my pulpit is on my Lake Fount (Al-Kauthar)."

**Narrator:** Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1888  
**Reference:** Book 29, Hadith 22 | https://sunnah.com/bukhari:1888  
**Source page:** sahih-bukhari-29-virtues-of-madinah.md, p.1

</details>

<details>
<summary><strong>Test 8: End boundary (Umar's supplication in Madinah)</strong></summary>

**Query:** In Sahih al-Bukhari Book 29 (Virtues of Madinah), what supplication did Umar bin Al-Khattab make in Hadith 1890 narrated by Zaid bin Aslam from his father?

**Agent Response:**

In **Sahih al-Bukhari 1890**, Book 29 - **Virtues of Madinah**, narrated by **Zaid bin Aslam from his father**, **`Umar** made this supplication:

**Arabic:**  
> اللَّهُمَّ ارْزُقْنِي شَهَادَةً فِي سَبِيلِكَ، وَاجْعَلْ مَوْتِي فِي بَلَدِ رَسُولِكَ صلى الله عليه وسلم

**English translation:**  
> “O Allah! Grant me martyrdom in Your cause, and let my death be in the city of Your Apostle.”

**Narrator:** Narrated **Zaid bin Aslam from his father**: `Umar said…  
**Hadith number:** **Sahih al-Bukhari 1890**  
**Reference:** **Book 29, Hadith 24** | https://sunnah.com/bukhari:1890 | **sahih-bukhari-29-virtues-of-madinah.md, p.1**

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay (Taun & Dajjal tidak masuk Madinah)</strong></summary>

**Query:** Menurut Kitab Fada'il al-Madinah (Book 29) dalam Sahih al-Bukhari, mengapakah wabak taun dan Dajjal tidak dapat memasuki Madinah?

**Agent Response:**

Menurut **Kitab 29 - Virtues of Madinah (كتاب فضائل المدينة)** dalam **Sahih al-Bukhari**, wabak taun (*al-ṭāʿūn*) dan **Ad-Dajjal** tidak dapat memasuki Madinah karena **malaikat menjaga pintu-pintu/jalan masuk (anqāb/niqāb) Madinah**. Untuk Ad-Dajjal, beberapa hadith dalam kitab yang sama juga menjelaskan bahwa malaikat berbaris menjaga entrances, dua malaikat menjaga tiap pintu dari tujuh gates, dan Ad-Dajjal dilarang melewati entrances sehingga ia mendarat di luar Madinah; Madinah juga diguncang tiga kali dan Allah mengeluarkan orang kafir dan munafik dari dalamnya.

---

## 1. Hadith utama: wabak taun dan Dajjal tidak masuk karena malaikat menjaga entrances Madinah

**Sahih al-Bukhari 1880**  
**Book:** 29 - Virtues of Madinah (كتاب فضائل المدينة)  
**Narrator:** Narrated Abu Huraira  
**In-book reference:** Book 29, Hadith 14  
**Reference:** Sahih al-Bukhari 1880 | https://sunnah.com/bukhari:1880  
**Source file/page:** (sahih-bukhari-29-virtues-of-madinah.md, p.1)

**Exact Arabic text:**  
حَدَّثَنَا إِسْمَاعِيلُ، قَالَ حَدَّثَنِي مَالِكٌ، عَنْ نُعَيْمِ بْنِ عَبْدِ اللَّهِ الْمُجْمِرِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم‏.‏ ‏ "‏ عَلَى أَنْقَابِ الْمَدِينَةِ مَلاَئِكَةٌ، لاَ يَدْخُلُهَا الطَّاعُونُ وَلاَ الدَّجَّالُ ‏"‏‏.‏

**Exact English translation:**  
Narrated Abu Huraira:Allah's Messenger (ﷺ) said, "There are angels guarding the entrances (or roads) of Medina, neither plague nor Ad-Dajjal will be able to enter it

**Penjelasan dari hadith ini:**  
Fakta bahwa **wabak taun dan Ad-Dajjal tidak dapat memasuki Madinah** disebutkan langsung dalam hadith ini, dan sebab yang disebut adalah **adanya malaikat yang menjaga entrances/roads Madinah**.  
*(sahih-bukhari-29-virtues-of-madinah.md, p.1)*

---

## 2. Hadith tentang Dajjal: malaikat berbaris menjaga entrances, dan Madinah diguncang serta mengeluarkan orang kafir/munafik

**Sahih al-Bukhari 1881**  
**Book:** 29 - Virtues of Madinah (كتاب فضائل المدينة)  
**Narrator:** Narrated Anas bin Malik  
**In-book reference:** Book 29, Hadith 15  
**Reference:** Sahih al-Bukhari 1881 | https://sunnah.com/bukhari:1881  
**Source file/page:** (sahih-bukhari-29-virtues-of-madinah.md, p.1)

**Exact Arabic text:**  
حَدَّثَنَا إِبْرَاهِيمُ بْنُ الْمُنْذِرِ، حَدَّثَنَا الْوَلِيدُ، حَدَّثَنَا أَبُو عَمْرٍو، حَدَّثَنَا إِسْحَاقُ، حَدَّثَنِي أَنَسُ بْنُ مَالِكٍ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ لَيْسَ مِنْ بَلَدٍ إِلاَّ سَيَطَؤُهُ الدَّجَّالُ، إِلاَّ مَكَّةَ وَالْمَدِينَةَ، لَيْسَ لَهُ مِنْ نِقَابِهَا نَقْبٌ إِلاَّ عَلَيْهِ الْمَلاَئِكَةُ صَافِّينَ، يَحْرُسُونَهَا، ثُمَّ تَرْجُفُ الْمَدِينَةُ بِأَهْلِهَا ثَلاَثَ رَجَفَاتٍ، فَيُخْرِجُ اللَّهُ كُلَّ كَافِرٍ وَمُنَافِقٍ ‏"‏‏.‏

**Exact English translation:**  
Narrated Anas bin Malik:The Prophet (ﷺ) said, "There will be no town which Ad-Dajjal will not enter except Mecca and Medina, and there will be no entrance (road) (of both Mecca and Medina) but the angels will be standing in rows guarding it against him, and then Medina will shake with its inhabitants thrice (i.e. three earthquakes will take place) and Allah will expel all the non-believers and the hypocrites from it

**Penjelasan dari hadith ini:**  
- **Tidak ada negeri yang akan dimasuki Ad-Dajjal kecuali Makkah dan Madinah tidak termasuk** *(sahih-bukhari-29-virtues-of-madinah.md, p.1)*.  
- **Setiap entrance/road dijaga malaikat yang berbaris** *(sahih-bukhari-29-virtues-of-madinah.md, p.1)*.  
- **Madinah akan diguncang tiga kali, lalu Allah mengeluarkan setiap orang kafir dan munafik** *(sahih-bukhari-29-virtues-of-madinah.md, p.1)*.

---

## 3. Hadith tentang tujuh gates Madinah dan dua malaikat di tiap gate

**Sahih al-Bukhari 1879**  
**Book:** 29 - Virtues of Madinah (كتاب فضائل المدينة)  
**Narrator:** Narrated Abu Bakra  
**In-book reference:** Book 29, Hadith 13  
**Reference:** Sahih al-Bukhari 1879 | https://sunnah.com/bukhari:1879  
**Source file/page:** (sahih-bukhari-29-virtues-of-madinah.md, p.1)

**Exact Arabic text:**  
حَدَّثَنَا عَبْدُ الْعَزِيزِ بْنُ عَبْدِ اللَّهِ، قَالَ حَدَّثَنِي إِبْرَاهِيمُ بْنُ سَعْدٍ، عَنْ أَبِيهِ، عَنْ جَدِّهِ، عَنْ أَبِي بَكْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ لاَ يَدْخُلُ الْمَدِينَةَ رُعْبُ الْمَسِيحِ الدَّجَّالِ، لَهَا يَوْمَئِذٍ سَبْعَةُ أَبْوَابٍ، عَلَى كُلِّ باب مَلَكَانِ ‏"‏‏.‏

**Exact English translation:**  
Narrated Abu Bakra:The Prophet (ﷺ) said, "The terror caused by Al-Masih Ad-Dajjal will not enter Medina and at that time Medina will have seven gates and there will be two angels at each gate guarding them

**Penjelasan dari hadith ini:**  
- **Ketakutan/teror yang disebabkan Al-Masih Ad-Dajjal tidak akan masuk Madinah** *(sahih-bukhari-29-virtues-of-madinah.md, p.1)*.  
- **Pada hari itu Madinah mempunyai tujuh gates, dan di setiap gate ada dua malaikat yang menjaganya** *(sahih-bukhari-29-virtues-of-madinah.md, p.1)*.

---

## 4. Hadith tentang Dajjal dilarang melewati entrances Madinah dan mendarat di luar Madinah

**Sahih al-Bukhari 1882**  
**Book:** 29 - Virtues of Madinah (كتاب فضائل المدينة)  
**Narrator:** Narrated Abu Sa`id Al-Khudri  
**In-book reference:** Book 29, Hadith 16  
**Reference:** Sahih al-Bukhari 1882 | https://sunnah.com/bukhari:1882  
**Source file/page:** (sahih-bukhari-29-virtues-of-madinah.md, p.1)

**Exact Arabic text:**  
حَدَّثَنَا يَحْيَى بْنُ بُكَيْرٍ، حَدَّثَنَا اللَّيْثُ، عَنْ عُقَيْلٍ، عَنِ ابْنِ شِهَابٍ، قَالَ أَخْبَرَنِي عُبَيْدُ اللَّهِ بْنُ عَبْدِ اللَّهِ بْنِ عُتْبَةَ، أَنَّ أَبَا سَعِيدٍ الْخُدْرِيَّ ـ رضى الله عنه ـ قَالَ حَدَّثَنَا رَسُولُ اللَّهِ صلى الله عليه وسلم حَدِيثًا طَوِيلاً عَنِ الدَّجَّالِ، فَكَانَ فِيمَا حَدَّثَنَا بِهِ أَنْ قَالَ ‏ "‏ يَأْتِي الدَّجَّالُ ـ وَهُوَ مُحَرَّمٌ عَلَيْهِ أَنْ يَدْخُلَ نِقَابَ الْمَدِينَةِ ـ بَعْضَ السِّبَاخِ الَّتِي بِالْمَدِينَةِ، فَيَخْرُجُ إِلَيْهِ يَوْمَئِذٍ رَجُلٌ، هُوَ خَيْرُ النَّاسِ ـ أَوْ مِنْ خَيْرِ النَّاسِ ـ فَيَقُولُ أَشْهَدُ أَنَّكَ الدَّجَّالُ، الَّذِي حَدَّثَنَا عَنْكَ رَسُولُ اللَّهِ صلى الله عليه وسلم حَدِيثَهُ، فَيَقُولُ الدَّجَّالُ أَرَأَيْتَ إِنْ قَتَلْتُ هَذَا ثُمَّ أَحْيَيْتُهُ، هَلْ تَشُكُّونَ فِي الأَمْرِ فَيَقُولُونَ لاَ‏.‏ فَيَقْتُلُهُ، ثُمَّ يُحْيِيهِ فَيَقُولُ حِينَ يُحْيِيهِ وَاللَّهِ مَا كُنْتُ قَطُّ أَشَدَّ بَصِيرَةً مِنِّي الْيَوْمَ، فَيَقُولُ الدَّجَّالُ أَقْتُلُهُ فَلاَ أُسَلَّطُ عَلَيْهِ ‏"‏‏.‏

**Exact English translation:**  
Narrated Abu Sa`id Al-Khudri:Allah's Messenger (ﷺ) told us a long narrative about Ad-Dajjal, and among the many things he mentioned, was his saying, "Ad-Dajjal will come and it will be forbidden for him to pass through the entrances of Medina. He will land in some of the salty barren areas (outside) Medina; on that day the best man or one of the best men will come up to him and say, 'I testify that you are the same Dajjal whose description was given to us by Allah's Messenger (ﷺ) .' Ad-Dajjal will say to the people, 'If I kill this man and bring him back to life again, will you doubt my claim?' They will say, 'No.' Then Ad-Dajjal will kill that man and bring him back to life. That man will say, 'Now I know your reality better than before.' Ad-Dajjal will say, 'I want to kill him but I cannot

**Penjelasan dari hadith ini:**  
- **Ad-Dajjal datang, dan dilarang baginya melewati entrances Madinah** *(sahih-bukhari-29-virtues-of-madinah.md, p.1)*.  
- **Ia akan mendarat di sebagian area salty barren outside Madinah** *(sahih-bukhari-29-virtues-of-madinah.md, p.1)*.

---

## Kesimpulan singkat

Berdasarkan hadith-hadith dalam **Sahih al-Bukhari, Book 29 - Virtues of Madinah**, **wabak taun dan Ad-Dajjal tidak dapat memasuki Madinah** karena:

1. **Malaikat menjaga entrances/roads Madinah**, sehingga neither plague nor Ad-Dajjal able to enter it.  
   *(Sahih al-Bukhari 1880; sahih-bukhari-29-virtues-of-madinah.md, p.1)*

2. Untuk **Ad-Dajjal**, penjagaan itu diperjelas dengan **malaikat berbaris menjaga entrances**, **dua malaikat di tiap gate dari tujuh gates**, dan **Dajjal dilarang melewati entrances** sehingga ia mendarat di luar Madinah.  
   *(Sahih al-Bukhari 1881, 1879, 1882; sahih-bukhari-29-virtues-of-madinah.md, p.1)*

3. Dalam konteks Ad-Dajjal, Madinah juga **diguncang tiga kali**, lalu **Allah mengeluarkan setiap orang kafir dan munafik** dari dalamnya.  
   *(Sahih al-Bukhari 1881; sahih-bukhari-29-virtues-of-madinah.md, p.1)*

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 30: Fasting)</strong></summary>

**Query:** According to the Book of Fasting (Book 30), what is the name of the gate in Paradise through which only those who fast will enter?

**Agent Response:**

I don’t have that in the knowledge base.

</details>
