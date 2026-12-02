# QA Report: Sahih al-Bukhari, Book 11 (Friday Prayer / Kitab al-Jumu'ah)

- **KB ID:** `sahih-bukhari-11-jumuah` (`v1.0.0`)
- **Date Tested:** 2026-12-03
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-11 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 16000`)
- **Chunks Verified:** `65 / 65` chunks (`65 / 65` distinct hadiths, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Muslims foremost on Friday) | What does Sahih al-Bukhari Book 11 (Friday Prayer) say about Muslims being the last to come yet foremost on the Day of Resurrection regarding Friday? Include Arabic and citation. | Sahih al-Bukhari 876 (`Abu Huraira`) | ✅ | ✅ | Retrieved 876 and 897 with verbatim Arabic, English, narrator, and Sunnah.com URLs |
| 2 | Early arrival rewards (camel to egg) | In Sahih al-Bukhari Book 11 (Friday Prayer), what are the rewards for arriving at the first, second, third, fourth, and fifth hour on Friday (camel, cow, ram, hen, egg)? Include citation. | Sahih al-Bukhari 881 (`Abu Huraira`) | ✅ | ✅ | Retrieved 881 and 929 with exact 5-hour reward hierarchy and citations |
| 3 | Thematic retrieval (Friday Ghusl) | What did Ibn Abbas say when Tawus asked him about taking a bath (Ghusl) on Friday in Sahih al-Bukhari Book 11? | Sahih al-Bukhari 884 (`Tawus` / `Ibn 'Abbas`) | ✅ | ✅ | Retrieved 884 and 885 with verbatim Arabic, English, and citations |
| 4 | Thematic retrieval (Angels at mosque gate) | What do the angels do at the gate of the mosque on Friday when people arrive and when the Imam sits on the pulpit in Sahih al-Bukhari Book 11? | Sahih al-Bukhari 929 (`Abu Huraira`) | ✅ | ✅ | Retrieved 881 and 929 describing angels recording arrivals and folding scrolls |
| 5 | Long narrative hadith (Rain during Khutbah) | Summarize the hadith of Anas bin Malik in Sahih al-Bukhari Book 11 about the drought when a man asked the Prophet during the Friday Khutbah to pray for rain. | Sahih al-Bukhari 933 (`Anas bin Malik`) | ✅ | ✅ | Retrieved 933 (and related 932) with accurate full summary and citations |
| 6 | Thematic retrieval (Keep quiet during Khutbah) | In Sahih al-Bukhari Book 11 (Friday Prayer), what did the Prophet say about telling your companion to keep quiet while the Imam is delivering the Khutbah? Include Arabic and citation. | Sahih al-Bukhari 934 (`Abu Huraira`) | ✅ | ✅ | Retrieved 934 with verbatim Arabic, English, narrator, and citation |
| 7 | End boundary (Afternoon nap after Jumu'ah) | What did Sahl report in Sahih al-Bukhari Book 11 about taking an afternoon nap after the Jumuah prayer? Include Arabic and citation. | Sahih al-Bukhari 941 (`Sahl`) | ✅ | ✅ | Retrieved 941 and 939 with verbatim Arabic, English, and citations |
| 8 | Cross-lingual (Malay query) | Apakah ganjaran datang awal ke solat Jumaat mengikut jam pertama hingga kelima (unta, lembu, kibas, ayam, telur) dalam Sahih al-Bukhari? Sertakan rujukan. | Sahih al-Bukhari 881 / 929 (`Abu Huraira`) | ✅ | ✅ | Answered accurately in Malay with Arabic, English, and Sunnah.com citations |
| 9 | Cross-lingual (Malay query) | Dalam Sahih al-Bukhari, apakah yang berlaku apabila seorang lelaki meminta Nabi berdoa memohon hujan semasa khutbah Jumaat? Sertakan rujukan. | Sahih al-Bukhari 933 (`Anas bin Malik`) | ✅ | ✅ | Answered accurately in Malay with Arabic, English, and Sunnah.com citations |
| 10 | Out-of-scope grounding (Book 12: Fear Prayer) | In Sahih al-Bukhari Book 12 (Fear Prayer / Salat al-Khawf), how did the Prophet lead the Fear Prayer in two groups? | Out of scope (Book 12 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Muslims foremost on Friday, Hadith 876)</strong></summary>

**Query:** What does Sahih al-Bukhari Book 11 (Friday Prayer) say about Muslims being the last to come yet foremost on the Day of Resurrection regarding Friday? Include Arabic and citation.

**Agent Response:**

From the retrieved passages of **Sahih al-Bukhari Book 11 (Friday Prayer)**, the statement about Muslims being “the last to come” but “foremost on the Day of Resurrection” regarding Friday is reported in two hadiths narrated by **Abu Huraira**.

---

## 1. Sahih al-Bukhari 876

**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 876 | In-book reference: Book 11, Hadith 1 | https://sunnah.com/bukhari:876 | sahih-bukhari-11-jumuah.md, p.1

**English translation:**

Narrated Abu Huraira:I heard Allah's Messenger (ﷺ) saying, "We (Muslims) are the last (to come) but (will be) the foremost on the Day of Resurrection though the former nations were given the Holy Scriptures before us. And this was their day (Friday) the celebration of which was made compulsory for them but they differed about it. So Allah gave us the guidance for it (Friday) and all the other people are behind us in this respect: the Jews' (holy day is) tomorrow (i.e. Saturday) and the Christians' (is) the day after tomorrow (i.e. Sunday)

**Arabic text:**

حَدَّثَنَا أَبُو الْيَمَانِ، قَالَ أَخْبَرَنَا شُعَيْبٌ، قَالَ حَدَّثَنَا أَبُو الزِّنَادِ، أَنَّ عَبْدَ الرَّحْمَنِ بْنَ هُرْمُزَ الأَعْرَجَ، مَوْلَى رَبِيعَةَ بْنِ الْحَارِثِ حَدَّثَهُ أَنَّهُ، سَمِعَ أَبَا هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّهُ سَمِعَ رَسُولَ اللَّهِ صلى الله عليه وسلم يَقُولُ ‏ "‏ نَحْنُ الآخِرُونَ السَّابِقُونَ يَوْمَ الْقِيَامَةِ، بَيْدَ أَنَّهُمْ أُوتُوا الْكِتَابَ مِنْ قَبْلِنَا، ثُمَّ هَذَا يَوْمُهُمُ الَّذِي فُرِضَ عَلَيْهِمْ فَاخْتَلَفُوا فِيهِ، فَهَدَانَا اللَّهُ، فَالنَّاسُ لَنَا فِيهِ تَبَعٌ، الْيَهُودُ غَدًا وَالنَّصَارَى بَعْدَ غَدٍ ‏"‏‏.‏

---

## 2. Sahih al-Bukhari 897

**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 897 | In-book reference: Book 11, Hadith 21 | https://sunnah.com/bukhari:897 | sahih-bukhari-11-jumuah.md, p.1

**English translation:**

Narrated Abu Huraira: Allah's Messenger (ﷺ) said "We are the last (to come amongst the nations) but (will be) the foremost on the Day of Resurrection. They were given the Holy Scripture before us and we were given the Quran after them. And this was the day (Friday) about which they differed and Allah gave us the guidance (for that). So tomorrow (i.e. Saturday) is the Jews' (day), and the day after tomorrow (i.e. Sunday) is the Christians'." The Prophet (ﷺ) remained silent (for a while) and then said, "It is obligatory for every Muslim that he should take a bath once in seven days, when he should wash his head and body

**Arabic text:**

حَدَّثَنَا مُسْلِمُ بْنُ إِبْرَاهِيمَ، قَالَ حَدَّثَنَا وُهَيْبٌ، قَالَ حَدَّثَنَا ابْنُ طَاوُسٍ، عَنْ أَبِيهِ، عَنْ أَبِي هُرَيْرَةَ، قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏"‏ نَحْنُ الآخِرُونَ السَّابِقُونَ يَوْمَ الْقِيَامَةِ، أُوتُوا الْكِتَابَ مِنْ قَبْلِنَا، وَأُوتِينَاهُ مِنْ بَعْدِهِمْ، فَهَذَا الْيَوْمُ الَّذِي اخْتَلَفُوا فِيهِ فَهَدَانَا اللَّهُ، فَغَدًا لِلْيَهُودِ وَبَعْدَ غَدٍ لِلنَّصَارَى ‏"‏‏.‏ فَسَكَتَ‏.‏ ثُمَّ قَالَ ‏"‏ حَقٌّ عَلَى كُلِّ مُسْلِمٍ أَنْ يَغْتَسِلَ فِي كُلِّ سَبْعَةِ أَيَّامٍ يَوْمًا يَغْسِلُ فِيهِ رَأْسَهُ وَجَسَدَهُ ‏"‏‏.‏	ثُمَّ قَالَ ‏"‏ حَقٌّ عَلَى كُلِّ مُسْلِمٍ أَنْ يَغْتَسِلَ فِي كُلِّ سَبْعَةِ أَيَّامٍ يَوْمًا يَغْسِلُ فِيهِ رَأْسَهُ وَجَسَدَهُ ‏"‏‏.‏

---

## Summary from Book 11

In **Sahih al-Bukhari Book 11 (Friday Prayer)**, these passages state that Muslims are **the last to come** but will be **foremost on the Day of Resurrection** in relation to Friday. They also state that previous peoples were given Scripture before Muslims, that Friday was prescribed for them but they differed about it, and that Allah guided the Muslims to Friday. The Jews’ day is described as **tomorrow**, meaning Saturday, and the Christians’ day as **the day after tomorrow**, meaning Sunday. Sahih al-Bukhari 897 additionally includes the statement that it is obligatory for every Muslim to take a bath once in seven days, washing his head and body.

**Sources:** Sahih al-Bukhari 876, p.1; Sahih al-Bukhari 897, p.1.

</details>

<details>
<summary><strong>Test 2: Early arrival rewards (Camel to egg, Hadith 881)</strong></summary>

**Query:** In Sahih al-Bukhari Book 11 (Friday Prayer), what are the rewards for arriving at the first, second, third, fourth, and fifth hour on Friday (camel, cow, ram, hen, egg)? Include citation.

**Agent Response:**

In Sahih al-Bukhari Book 11 (Friday Prayer), the rewards for arriving on Friday are:

- **First hour:** like sacrificing a **camel** (in Allah’s cause) - Sahih al-Bukhari 881, Book 11, Hadith 6, `sahih-bukhari-11-jumuah.md`, p.1.  
- **Second hour:** like sacrificing a **cow** - Sahih al-Bukhari 881, Book 11, Hadith 6, `sahih-bukhari-11-jumuah.md`, p.1.  
- **Third hour:** like sacrificing a **horned ram** - Sahih al-Bukhari 881, Book 11, Hadith 6, `sahih-bukhari-11-jumuah.md`, p.1.  
- **Fourth hour:** like sacrificing a **hen** - Sahih al-Bukhari 881, Book 11, Hadith 6, `sahih-bukhari-11-jumuah.md`, p.1.  
- **Fifth hour:** like offering an **egg** - Sahih al-Bukhari 881, Book 11, Hadith 6, `sahih-bukhari-11-jumuah.md`, p.1.  

## Primary citation with explicit hours

**Narrator:** Abu Huraira  
**Hadith number:** Sahih al-Bukhari 881  
**In-book reference:** Book 11, Hadith 6  
**Reference:** https://sunnah.com/bukhari:881  
**Source/page:** `sahih-bukhari-11-jumuah.md`, p.1  

### English translation
Narrated Abu Huraira:Allah's Messenger (ﷺ) said, "Any person who takes a bath on Friday like the bath of Janaba and then goes for the prayer (in the first hour i.e. early), it is as if he had sacrificed a camel (in Allah's cause); and whoever goes in the second hour it is as if he had sacrificed a cow; and whoever goes in the third hour, then it is as if he had sacrificed a horned ram; and if one goes in the fourth hour, then it is as if he had sacrificed a hen; and whoever goes in the fifth hour then it is as if he had offered an egg. When the Imam comes out (i.e. starts delivering the Khutba), the angels present themselves to listen to the Khutba

### Arabic text
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنْ سُمَىٍّ، مَوْلَى أَبِي بَكْرِ بْنِ عَبْدِ الرَّحْمَنِ عَنْ أَبِي صَالِحٍ السَّمَّانِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ مَنِ اغْتَسَلَ يَوْمَ الْجُمُعَةِ غُسْلَ الْجَنَابَةِ ثُمَّ رَاحَ فَكَأَنَّمَا قَرَّبَ بَدَنَةً، وَمَنْ رَاحَ فِي السَّاعَةِ الثَّانِيَةِ فَكَأَنَّمَا قَرَّبَ بَقَرَةً، وَمَنْ رَاحَ فِي السَّاعَةِ الثَّالِثَةِ فَكَأَنَّمَا قَرَّبَ كَبْشًا أَقْرَنَ، وَمَنْ رَاحَ فِي السَّاعَةِ الرَّابِعَةِ فَكَأَنَّمَا قَرَّبَ دَجَاجَةً، وَمَنْ رَاحَ فِي السَّاعَةِ الْخَامِسَةِ فَكَأَنَّمَا قَرَّبَ بَيْضَةً، فَإِذَا خَرَجَ الإِمَامُ حَضَرَتِ الْمَلاَئِكَةُ يَسْتَمِعُونَ الذِّكْرَ ‏"‏‏.‏  

## Supporting parallel citation

**Narrator:** Abu Huraira  
**Hadith number:** Sahih al-Bukhari 929  
**In-book reference:** Book 11, Hadith 53  
**Reference:** https://sunnah.com/bukhari:929  
**Source/page:** `sahih-bukhari-11-jumuah.md`, p.1  

### English translation
Narrated Abu Huraira:The Prophet (ﷺ) said, "When it is a Friday, the angels stand at the gate of the mosque and keep on writing the names of the persons coming to the mosque in succession according to their arrivals. The example of the one who enters the mosque in the earliest hour is that of one offering a camel (in sacrifice). The one coming next is like one offering a cow and then a ram and then a chicken and then an egg respectively. When the Imam comes out (for Jumua prayer) they (i.e. angels) fold their papers and listen to the Khutba

### Arabic text
حَدَّثَنَا آدَمُ، قَالَ حَدَّثَنَا ابْنُ أَبِي ذِئْبٍ، عَنِ الزُّهْرِيِّ، عَنْ أَبِي عَبْدِ اللَّهِ الأَغَرِّ، عَنْ أَبِي هُرَيْرَةَ، قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ إِذَا كَانَ يَوْمُ الْجُمُعَةِ، وَقَفَتِ الْمَلاَئِكَةُ عَلَى باب الْمَسْجِدِ يَكْتُبُونَ الأَوَّلَ فَالأَوَّلَ، وَمَثَلُ الْمُهَجِّرِ كَمَثَلِ الَّذِي يُهْدِي بَدَنَةً، ثُمَّ كَالَّذِي يُهْدِي بَقَرَةً، ثُمَّ كَبْشًا، ثُمَّ دَجَاجَةً، ثُمَّ بَيْضَةً، فَإِذَا خَرَجَ الإِمَامُ طَوَوْا صُحُفَهُمْ، وَيَسْتَمِعُونَ الذِّكْرَ ‏"‏‏.‏

</details>

<details>
<summary><strong>Test 3: Thematic retrieval (Friday Ghusl, Hadith 884)</strong></summary>

**Query:** What did Ibn Abbas say when Tawus asked him about taking a bath (Ghusl) on Friday in Sahih al-Bukhari Book 11?

**Agent Response:**

In Sahih al-Bukhari Book 11, when Tawus asked Ibn `Abbas about the Friday bath, Ibn `Abbas affirmed the bath but said he did not know about perfume/oil.

### 1. Sahih al-Bukhari 884 - Ibn `Abbas’s reply about the bath and perfume
**Narrator:** Narrated Tawus  
**Hadith number:** Sahih al-Bukhari 884  
**In-book reference:** Book 11, Hadith 9  
**Reference:** https://sunnah.com/bukhari:884  
**Source/page:** sahih-bukhari-11-jumuah.md, p.1  

**Arabic text:**
حَدَّثَنَا أَبُو الْيَمَانِ، قَالَ أَخْبَرَنَا شُعَيْبٌ، عَنِ الزُّهْرِيِّ، قَالَ طَاوُسٌ قُلْتُ لاِبْنِ عَبَّاسٍ ذَكَرُوا أَنَّ النَّبِيَّ صلى الله عليه وسلم قَالَ ‏ "‏ اغْتَسِلُوا يَوْمَ الْجُمُعَةِ وَاغْسِلُوا رُءُوسَكُمْ وَإِنْ لَمْ تَكُونُوا جُنُبًا، وَأَصِيبُوا مِنَ الطِّيبِ ‏"‏‏.‏ قَالَ ابْنُ عَبَّاسٍ أَمَّا الْغُسْلُ فَنَعَمْ، وَأَمَّا الطِّيبُ فَلاَ أَدْرِي‏.‏

**English translation:**
Narrated Tawus: I said to Ibn `Abbas, "The people are narrating that the Prophet (ﷺ) said, 'Take a bath on Friday and wash your heads (i.e. take a thorough bath) even though you were not Junub and use perfume'." On that Ibn `Abbas replied, "I know about the bath, (i.e. it is essential) but I do not know about the perfume (i.e. whether it is essential or not)"

**What Ibn `Abbas said:**
He said: “I know about the bath, (i.e. it is essential) but I do not know about the perfume (i.e. whether it is essential or not).”  
Source: sahih-bukhari-11-jumuah.md, p.1

---

### 2. Sahih al-Bukhari 885 - Related narration about perfume or oil
**Narrator:** Narrated Tawus  
**Hadith number:** Sahih al-Bukhari 885  
**In-book reference:** Book 11, Hadith 10  

**Reference:** https://sunnah.com/bukhari:885  
**Source/page:** sahih-bukhari-11-jumuah.md, p.1  

**Arabic text:**
حَدَّثَنَا إِبْرَاهِيمُ بْنُ مُوسَى، قَالَ أَخْبَرَنَا هِشَامٌ، أَنَّ ابْنَ جُرَيْجٍ، أَخْبَرَهُمْ قَالَ أَخْبَرَنِي إِبْرَاهِيمُ بْنُ مَيْسَرَةَ، عَنْ طَاوُسٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ أَنَّهُ ذَكَرَ قَوْلَ النَّبِيِّ صلى الله عليه وسلم فِي الْغُسْلِ يَوْمَ الْجُمُعَةِ فَقُلْتُ لاِبْنِ عَبَّاسٍ أَيَمَسُّ طِيبًا أَوْ دُهْنًا إِنْ كَانَ عِنْدَ أَهْلِهِ فَقَالَ لاَ أَعْلَمُهُ‏.‏

**English translation:**
Narrated Tawus: Ibn `Abbas mentioned the statement of the Prophet (ﷺ) regarding the taking of a bath on Friday and then I asked him whether the Prophet (ﷺ) had ordered perfume or (hair) oil to be used if they could be found in one's house. He (Ibn `Abbas) replied that he did not know about it

**What Ibn `Abbas said:**
He replied that he did not know about it.  
Source: sahih-bukhari-11-jumuah.md, p.1

</details>

<details>
<summary><strong>Test 4: Thematic retrieval (Angels at mosque gate, Hadith 929)</strong></summary>

**Query:** What do the angels do at the gate of the mosque on Friday when people arrive and when the Imam sits on the pulpit in Sahih al-Bukhari Book 11?

**Agent Response:**

In **Sahih al-Bukhari Book 11 (Friday Prayer)**, the retrieved passages describe the angels as follows:

- **When people arrive on Friday:** the angels stand at the gate of the mosque and write the arrivals in succession.  
- **When the Imam comes out for the Jumu‘ah prayer / Khutba:** the angels fold their papers and listen to the Khutba.  
- The passages do **not explicitly say “sits on the pulpit”**; they say **“When the Imam comes out”** (and in one translation, “i.e. starts delivering the Khutba”).

---

## 1. Sahih al-Bukhari 929 - Book 11, Hadith 53

**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 929 | In-book reference: Book 11, Hadith 53 | https://sunnah.com/bukhari:929  
**Page:** `sahih-bukhari-11-jumuah.md, p.1`

### Arabic text
> حَدَّثَنَا آدَمُ، قَالَ حَدَّثَنَا ابْنُ أَبِي ذِئْبٍ، عَنِ الزُّهْرِيِّ، عَنْ أَبِي عَبْدِ اللَّهِ الأَغَرِّ، عَنْ أَبِي هُرَيْرَةَ، قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ إِذَا كَانَ يَوْمُ الْجُمُعَةِ، وَقَفَتِ الْمَلاَئِكَةُ عَلَى باب الْمَسْجِدِ يَكْتُبُونَ الأَوَّلَ فَالأَوَّلَ، وَمَثَلُ الْمُهَجِّرِ كَمَثَلِ الَّذِي يُهْدِي بَدَنَةً، ثُمَّ كَالَّذِي يُهْدِي بَقَرَةً، ثُمَّ كَبْشًا، ثُمَّ دَجَاجَةً، ثُمَّ بَيْضَةً، فَإِذَا خَرَجَ الإِمَامُ طَوَوْا صُحُفَهُمْ، وَيَسْتَمِعُونَ الذِّكْرَ ‏"‏‏.‏

### English translation
> Narrated Abu Huraira:The Prophet (ﷺ) said, "When it is a Friday, the angels stand at the gate of the mosque and keep on writing the names of the persons coming to the mosque in succession according to their arrivals. The example of the one who enters the mosque in the earliest hour is that of one offering a camel (in sacrifice). The one coming next is like one offering a cow and then a ram and then a chicken and then an egg respectively. When the Imam comes out (for Jumua prayer) they (i.e. angels) fold their papers and listen to the Khutba

---

## 2. Sahih al-Bukhari 881 - Book 11, Hadith 6

**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 881 | In-book reference: Book 11, Hadith 6 | https://sunnah.com/bukhari:881  
**Page:** `sahih-bukhari-11-jumuah.md, p.1`

### Arabic text
> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنْ سُمَىٍّ، مَوْلَى أَبِي بَكْرِ بْنِ عَبْدِ الرَّحْمَنِ عَنْ أَبِي صَالِحٍ السَّمَّانِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ مَنِ اغْتَسَلَ يَوْمَ الْجُمُعَةِ غُسْلَ الْجَنَابَةِ ثُمَّ رَاحَ فَكَأَنَّمَا قَرَّبَ بَدَنَةً، وَمَنْ رَاحَ فِي السَّاعَةِ الثَّانِيَةِ فَكَأَنَّمَا قَرَّبَ بَقَرَةً، وَمَنْ رَاحَ فِي السَّاعَةِ الثَّالِثَةِ فَكَأَنَّمَا قَرَّبَ كَبْشًا أَقْرَنَ، وَمَنْ رَاحَ فِي السَّاعَةِ الرَّابِعَةِ فَكَأَنَّمَا قَرَّبَ دَجَاجَةً، وَمَنْ رَاحَ فِي السَّاعَةِ الْخَامِسَةِ فَكَأَنَّمَا قَرَّبَ بَيْضَةً، فَإِذَا خَرَجَ الإِمَامُ حَضَرَتِ الْمَلاَئِكَةُ يَسْتَمِعُونَ الذِّكْرَ ‏"‏‏.‏

### English translation
> Narrated Abu Huraira:Allah's Messenger (ﷺ) said, "Any person who takes a bath on Friday like the bath of Janaba and then goes for the prayer (in the first hour i.e. early), it is as if he had sacrificed a camel (in Allah's cause); and whoever goes in the second hour it is as if he had sacrificed a cow; and whoever goes in the third hour, then it is as if he had sacrificed a horned ram; and if one goes in the fourth hour, then it is as if he had sacrificed a hen; and whoever goes in the fifth hour then it is as if he had offered an egg. When the Imam comes out (i.e. starts delivering the Khutba), the angels present themselves to listen to the Khutba

</details>

<details>
<summary><strong>Test 5: Long narrative hadith (Rain during Khutbah, Hadith 933)</strong></summary>

**Query:** Summarize the hadith of Anas bin Malik in Sahih al-Bukhari Book 11 about the drought when a man asked the Prophet during the Friday Khutbah to pray for rain.

**Agent Response:**

## Main hadith: Sahih al-Bukhari 933 - Book 11, Friday Prayer

**Narrator:** Narrated Anas bin Malik  
**Hadith number:** Sahih al-Bukhari 933  
**In-book reference:** Book 11, Hadith 57  
**Reference:** https://sunnah.com/bukhari:933  
**Source page:** (sahih-bukhari-11-jumuah.md, p.1)

### Summary from the retrieved passage

- During the lifetime of the Prophet ﷺ, the people were afflicted with drought/famine. (Sahih al-Bukhari 933, Book 11, Hadith 57, sahih-bukhari-11-jumuah.md, p.1)
- While the Prophet ﷺ was delivering the Friday Khutbah, a Bedouin stood up and complained that possessions were being destroyed and children were hungry, asking the Prophet ﷺ to invoke Allah for rain. (Sahih al-Bukhari 933, Book 11, Hadith 57, sahih-bukhari-11-jumuah.md, p.1)
- The Prophet ﷺ raised his hands, and although there was not a trace of cloud in the sky, clouds gathered like mountains, and rain fell on the Prophet’s beard before he descended from the pulpit. (Sahih al-Bukhari 933, Book 11, Hadith 57, sahih-bukhari-11-jumuah.md, p.1)
- It rained that day, the next day, the third day, the fourth day, until the following Friday. (Sahih al-Bukhari 933, Book 11, Hadith 57, sahih-bukhari-11-jumuah.md, p.1)
- Then the same Bedouin, or another man, stood up and complained that houses had collapsed and possessions/livestock had drowned, asking the Prophet ﷺ to invoke Allah for protection. (Sahih al-Bukhari 933, Book 11, Hadith 57, sahih-bukhari-11-jumuah.md, p.1)
- The Prophet ﷺ raised both hands and said: **“O Allah! Round about us and not on us.”** Wherever he pointed, the clouds dispersed, Medina’s sky became clear like a hole between the clouds, the valley of Qanat remained flooded for one month, and people reported abundant rain. (Sahih al-Bukhari 933, Book 11, Hadith 57, sahih-bukhari-11-jumuah.md, p.1)

### Exact Arabic text

> حَدَّثَنَا إِبْرَاهِيمُ بْنُ الْمُنْذِرِ، قَالَ حَدَّثَنَا الْوَلِيدُ، قَالَ حَدَّثَنَا أَبُو عَمْرٍو، قَالَ حَدَّثَنِي إِسْحَاقُ بْنُ عَبْدِ اللَّهِ بْنِ أَبِي طَلْحَةَ، عَنْ أَنَسِ بْنِ مَالِكٍ، قَالَ أَصَابَتِ النَّاسَ سَنَةٌ عَلَى عَهْدِ النَّبِيِّ صلى الله عليه وسلم فَبَيْنَا النَّبِيُّ صلى الله عليه وسلم يَخْطُبُ فِي يَوْمِ جُمُعَةٍ قَامَ أَعْرَابِيٌّ فَقَالَ يَا رَسُولَ اللَّهِ هَلَكَ الْمَالُ وَجَاعَ الْعِيَالُ، فَادْعُ اللَّهَ لَنَا‏.‏ فَرَفَعَ يَدَيْهِ، وَمَا نَرَى فِي السَّمَاءِ قَزَعَةً، فَوَالَّذِي نَفْسِي بِيَدِهِ مَا وَضَعَهَا حَتَّى ثَارَ السَّحَابُ أَمْثَالَ الْجِبَالِ، ثُمَّ لَمْ يَنْزِلْ عَنْ مِنْبَرِهِ حَتَّى رَأَيْتُ الْمَطَرَ يَتَحَادَرُ عَلَى لِحْيَتِهِ صلى الله عليه وسلم فَمُطِرْنَا يَوْمَنَا ذَلِكَ، وَمِنَ الْغَدِ، وَبَعْدَ الْغَدِ وَالَّذِي يَلِيهِ، حَتَّى الْجُمُعَةِ الأُخْرَى، وَقَامَ ذَلِكَ الأَعْرَابِيُّ ـ أَوْ قَالَ غَيْرُهُ ـ فَقَالَ يَا رَسُولَ اللَّهِ، تَهَدَّمَ الْبِنَاءُ وَغَرِقَ الْمَالُ، فَادْعُ اللَّهَ لَنَا‏.‏ فَرَفَعَ يَدَيْهِ، فَقَالَ ‏ "‏ اللَّهُمَّ حَوَالَيْنَا، وَلاَ عَلَيْنَا ‏"‏‏.‏ فَمَا يُشِيرُ بِيَدِهِ إِلَى نَاحِيَةٍ مِنَ السَّحَابِ إِلاَّ انْفَرَجَتْ، وَصَارَتِ الْمَدِينَةُ مِثْلَ الْجَوْبَةِ، وَسَالَ الْوَادِي قَنَاةُ شَهْرًا، وَلَمْ يَجِئْ أَحَدٌ مِنْ نَاحِيَةٍ إِلاَّ حَدَّثَ بِالْجَوْدِ‏.‏  
> (sahih-bukhari-11-jumuah.md, p.1)

### Exact English translation

> Narrated Anas bin Malik:Once in the lifetime of the Prophet (ﷺ) the people were afflicted with drought (famine). While the Prophet (ﷺ) was delivering the Khutba on a Friday, a Bedouin stood up and said, "O, Allah's Messenger (ﷺ)! Our possessions are being destroyed and the children are hungry; Please invoke Allah (for rain)". So the Prophet (ﷺ) raised his hands. At that time there was not a trace of cloud in the sky. By Him in Whose Hands my soul is as soon as he lowered his hands, clouds gathered like mountains, and before he got down from the pulpit, I saw the rain falling on the beard of the Prophet. It rained that day, the next day, the third day, the fourth day till the next Friday. The same Bedouin or another man stood up and said, "O Allah's Messenger (ﷺ)! The houses have collapsed, our possessions and livestock have been drowned; Please invoke Allah (to protect us)". So the Prophet (ﷺ) raised both his hands and said, "O Allah! Round about us and not on us". So, in whatever direction he pointed with his hands, the clouds dispersed and cleared away, and Medina's (sky) became clear as a hole in between the clouds. The valley of Qanat remained flooded, for one month, none came from outside but talked about the abundant rain  
> (sahih-bukhari-11-jumuah.md, p.1)

---

## Related shorter hadith also in Book 11: Sahih al-Bukhari 932

**Narrator:** Narrated Anas  
**Hadith number:** Sahih al-Bukhari 932  
**In-book reference:** Book 11, Hadith 56  
**Reference:** https://sunnah.com/bukhari:932  
**Source page:** (sahih-bukhari-11-jumuah.md, p.1)

### Summary from the retrieved passage

- While the Prophet ﷺ was delivering the Friday Khutbah, a man stood up and said that livestock and sheep were dying, asking the Prophet ﷺ to pray to Allah for rain. (Sahih al-Bukhari 932, Book 11, Hadith 56, sahih-bukhari-11-jumuah.md, p.1)
- The Prophet ﷺ raised both his hands and invoked Allah for rain. (Sahih al-Bukhari 932, Book 11, Hadith 56, sahih-bukhari-11-jumuah.md, p.1)

### Exact Arabic text

> حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا حَمَّادُ بْنُ زَيْدٍ، عَنْ عَبْدِ الْعَزِيزِ، عَنْ أَنَسٍ،‏.‏ وَعَنْ يُونُسَ، عَنْ ثَابِتٍ، عَنْ أَنَسٍ، قَالَ بَيْنَمَا النَّبِيُّ صلى الله عليه وسلم يَخْطُبُ يَوْمَ الْجُمُعَةِ إِذْ قَامَ رَجُلٌ فَقَالَ يَا رَسُولَ اللَّهِ، هَلَكَ الْكُرَاعُ، وَهَلَكَ الشَّاءُ، فَادْعُ اللَّهَ أَنْ يَسْقِيَنَا‏.‏ فَمَدَّ يَدَيْهِ وَدَعَا‏.‏  
> (sahih-bukhari-11-jumuah.md, p.1)

### Exact English translation

> Narrated Anas:While the Prophet (ﷺ) was delivering the Khutba on a Friday, a man stood up and said, "O, Allah's Apostle! The livestock and the sheep are dying, so pray to Allah for rain." So he (the Prophet) raised both his hands and invoked Allah (for it)  
> (sahih-bukhari-11-jumuah.md, p.1)

</details>

<details>
<summary><strong>Test 6: Thematic retrieval (Keep quiet during Khutbah, Hadith 934)</strong></summary>

**Query:** In Sahih al-Bukhari Book 11 (Friday Prayer), what did the Prophet say about telling your companion to keep quiet while the Imam is delivering the Khutbah? Include Arabic and citation.

**Agent Response:**

In Sahih al-Bukhari Book 11 (Friday Prayer), the Prophet ﷺ said that if you tell your companion to be quiet while the Imam is delivering the Khutbah, you have committed a vain/evil act.

**English translation:**  
Narrated Abu Huraira: Allah’s Messenger (ﷺ) said, “When the Imam is delivering the Khutba, and you ask your companion to keep quiet and listen, then no doubt you have done an evil act.”  
**Source:** Sahih al-Bukhari 934 | In-book reference: Book 11, Hadith 58 | https://sunnah.com/bukhari:934 | `sahih-bukhari-11-jumuah.md`, p.1

**Arabic text:**  
حَدَّثَنَا يَحْيَى بْنُ بُكَيْرٍ، قَالَ حَدَّثَنَا اللَّيْثُ، عَنْ عُقَيْلٍ، عَنِ ابْنِ شِهَابٍ، قَالَ أَخْبَرَنِي سَعِيدُ بْنُ الْمُسَيَّبِ، أَنَّ أَبَا هُرَيْرَةَ، أَخْبَرَهُ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏"‏ إِذَا قُلْتَ لِصَاحِبِكَ يَوْمَ الْجُمُعَةِ أَنْصِتْ‏.‏ وَالإِمَامُ يَخْطُبُ فَقَدْ لَغَوْتَ ‏"‏‏.‏  
**Source:** Sahih al-Bukhari 934 | In-book reference: Book 11, Hadith 58 | https://sunnah.com/bukhari:934 | `sahih-bukhari-11-jumuah.md`, p.1

</details>

<details>
<summary><strong>Test 7: End boundary (Afternoon nap after Jumu'ah, Hadith 941)</strong></summary>

**Query:** What did Sahl report in Sahih al-Bukhari Book 11 about taking an afternoon nap after the Jumuah prayer? Include Arabic and citation.

**Agent Response:**

Sahl reported in **Sahih al-Bukhari, Book 11 (Friday Prayer)** that they used to pray Jumu‘ah with the Prophet ﷺ and then take an afternoon nap.

### Sahih al-Bukhari 941
**Narrator:** Narrated Sahl  
**English translation:**  
Narrated Sahl: We used to offer the Jumua prayer with the Prophet (ﷺ) and then take the afternoon nap

**Arabic:**  
حَدَّثَنَا سَعِيدُ بْنُ أَبِي مَرْيَمَ، قَالَ حَدَّثَنَا أَبُو غَسَّانَ، قَالَ حَدَّثَنِي أَبُو حَازِمٍ، عَنْ سَهْلٍ، قَالَ كُنَّا نُصَلِّي مَعَ النَّبِيِّ صلى الله عليه وسلم الْجُمُعَةَ ثُمَّ تَكُونُ الْقَائِلَةُ.

**Citation:**  
Sahih al-Bukhari 941 | In-book reference: Book 11, Hadith 65 | https://sunnah.com/bukhari:941 | (sahih-bukhari-11-jumuah.md, p.1)

---

There is also a related report from Sahl with an addition that they did not have an afternoon nap or a meal except after Jumu‘ah:

### Sahih al-Bukhari 939
**Narrator:** Narrated Sahl  
**English translation:**  
Narrated Sahl: As above with the addition: We never had an afternoon nap nor meals except after offering the Jumua prayer

**Arabic:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مَسْلَمَةَ، قَالَ حَدَّثَنَا ابْنُ أَبِي حَازِمٍ، عَنْ أَبِيهِ، عَنْ سَهْلٍ، بِهَذَا وَقَالَ مَا كُنَّا نَقِيلُ وَلاَ نَتَغَدَّى إِلاَّ بَعْدَ الْجُمُعَةِ.

**Citation:**  
Sahih al-Bukhari 939 | In-book reference: Book 11, Hadith 63 | https://sunnah.com/bukhari:939 | (sahih-bukhari-11-jumuah.md, p.1)

</details>

<details>
<summary><strong>Test 8: Cross-lingual Malay query (Early arrival rewards, Hadith 881/929)</strong></summary>

**Query:** Apakah ganjaran datang awal ke solat Jumaat mengikut jam pertama hingga kelima (unta, lembu, kibas, ayam, telur) dalam Sahih al-Bukhari? Sertakan rujukan.

**Agent Response:**

Berdasarkan pengetahuan yang diperoleh, ganjaran datang awal ke masjid untuk solat Jumaat pada hari Jumaat disebut dalam dua hadis **Sahih al-Bukhari**: **929** dan **881**. Hadis **881** menyebut secara eksplisit jam pertama hingga kelima, manakala hadis **929** menyebut urutan paling awal, kemudian seterusnya.

---

## 1) Sahih al-Bukhari 929

**Narrator:** Narrated Abu Huraira:  
**Reference:** Sahih al-Bukhari 929 | In-book reference: Book 11, Hadith 53 | https://sunnah.com/bukhari:929 | (sahih-bukhari-11-jumuah.md, p.1)

**Teks Arab:**
> حَدَّثَنَا آدَمُ، قَالَ حَدَّثَنَا ابْنُ أَبِي ذِئْبٍ، عَنِ الزُّهْرِيِّ، عَنْ أَبِي عَبْدِ اللَّهِ الأَغَرِّ، عَنْ أَبِي هُرَيْرَةَ، قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ إِذَا كَانَ يَوْمُ الْجُمُعَةِ، وَقَفَتِ الْمَلاَئِكَةُ عَلَى باب الْمَسْجِدِ يَكْتُبُونَ الأَوَّلَ فَالأَوَّلَ، وَمَثَلُ الْمُهَجِّرِ كَمَثَلِ الَّذِي يُهْدِي بَدَنَةً، ثُمَّ كَالَّذِي يُهْدِي بَقَرَةً، ثُمَّ كَبْشًا، ثُمَّ دَجَاجَةً، ثُمَّ بَيْضَةً، فَإِذَا خَرَجَ الإِمَامُ طَوَوْا صُحُفَهُمْ، وَيَسْتَمِعُونَ الذِّكْرَ ‏"‏‏.‏

**Terjemahan Inggeris:**
> Narrated Abu Huraira:The Prophet (ﷺ) said, "When it is a Friday, the angels stand at the gate of the mosque and keep on writing the names of the persons coming to the mosque in succession according to their arrivals. The example of the one who enters the mosque in the earliest hour is that of one offering a camel (in sacrifice). The one coming next is like one offering a cow and then a ram and then a chicken and then an egg respectively. When the Imam comes out (for Jumua prayer) they (i.e. angels) fold their papers and listen to the Khutba

---

## 2) Sahih al-Bukhari 881

**Narrator:** Narrated Abu Huraira:  
**Reference:** Sahih al-Bukhari 881 | In-book reference: Book 11, Hadith 6 | https://sunnah.com/bukhari:881 | (sahih-bukhari-11-jumuah.md, p.1)

**Teks Arab:**
> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنْ سُمَىٍّ، مَوْلَى أَبِي بَكْرِ بْنِ عَبْدِ الرَّحْمَنِ عَنْ أَبِي صَالِحٍ السَّمَّانِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ مَنِ اغْتَسَلَ يَوْمَ الْجُمُعَةِ غُسْلَ الْجَنَابَةِ ثُمَّ رَاحَ فَكَأَنَّمَا قَرَّبَ بَدَنَةً، وَمَنْ رَاحَ فِي السَّاعَةِ الثَّانِيَةِ فَكَأَنَّمَا قَرَّبَ بَقَرَةً، وَمَنْ رَاحَ فِي السَّاعَةِ الثَّالِثَةِ فَكَأَنَّمَا قَرَّبَ كَبْشًا أَقْرَنَ، وَمَنْ رَاحَ فِي السَّاعَةِ الرَّابِعَةِ فَكَأَنَّمَا قَرَّبَ دَجَاجَةً، وَمَنْ رَاحَ فِي السَّاعَةِ الْخَامِسَةِ فَكَأَنَّمَا قَرَّبَ بَيْضَةً، فَإِذَا خَرَجَ الإِمَامُ حَضَرَتِ الْمَلاَئِكَةُ يَسْتَمِعُونَ الذِّكْرَ ‏"‏‏.‏

**Terjemahan Inggeris:**
> Narrated Abu Huraira:Allah's Messenger (ﷺ) said, "Any person who takes a bath on Friday like the bath of Janaba and then goes for the prayer (in the first hour i.e. early), it is as if he had sacrificed a camel (in Allah's cause); and whoever goes in the second hour it is as if he had sacrificed a cow; and whoever goes in the third hour, then it is as if he had sacrificed a horned ram; and if one goes in the fourth hour, then it is as if he had sacrificed a hen; and whoever goes in the fifth hour then it is as if he had offered an egg. When the Imam comes out (i.e. starts delivering the Khutba), the angels present themselves to listen to the Khutba

---

## Ringkasan ganjaran mengikut jam / urutan

| Jam / urutan | Ganjaran | Rujukan |
|---|---|---|
| Paling awal / jam pertama | Seperti mengorbankan **unta** | Sahih al-Bukhari 929, (sahih-bukhari-11-jumuah.md, p.1); Sahih al-Bukhari 881, (sahih-bukhari-11-jumuah.md, p.1) |
| Kedua | Seperti mengorbankan **lembu** | Sahih al-Bukhari 929, (sahih-bukhari-11-jumuah.md, p.1); Sahih al-Bukhari 881, (sahih-bukhari-11-jumuah.md, p.1) |
| Ketiga | Seperti mengorbankan **kibas**; dalam 881 disebut **kibas bertanduk** | Sahih al-Bukhari 929, (sahih-bukhari-11-jumuah.md, p.1); Sahih al-Bukhari 881, (sahih-bukhari-11-jumuah.md, p.1) |
| Keempat | Seperti mengorbankan **ayam** | Sahih al-Bukhari 929, (sahih-bukhari-11-jumuah.md, p.1); Sahih al-Bukhari 881, (sahih-bukhari-11-jumuah.md, p.1) |
| Kelima | Seperti mempersembahkan **telur** | Sahih al-Bukhari 929, (sahih-bukhari-11-jumuah.md, p.1); Sahih al-Bukhari 881, (sahih-bukhari-11-jumuah.md, p.1) |

**Kesimpulan berdasarkan hadis:**  
Sesiapa yang datang lebih awal ke masjid pada hari Jumaat, ganjarannya seperti mengorbankan unta, kemudian lembu, kemudian kibas, kemudian ayam, kemudian telur mengikut urutan kedatangan / jam; dan apabila imam keluar, malaikat melipat catatan mereka dan mendengarkan khutbah.  
Rujukan: Sahih al-Bukhari 929, (sahih-bukhari-11-jumuah.md, p.1); Sahih al-Bukhari 881, (sahih-bukhari-11-jumuah.md, p.1)

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay query (Rain during Khutbah, Hadith 933)</strong></summary>

**Query:** Dalam Sahih al-Bukhari, apakah yang berlaku apabila seorang lelaki meminta Nabi berdoa memohon hujan semasa khutbah Jumaat? Sertakan rujukan.

**Agent Response:**

Dalam Sahih al-Bukhari, apabila seorang lelaki meminta Nabi ﷺ berdoa memohon hujan semasa khutbah Jumaat, Nabi ﷺ mengangkat kedua tangannya dan berdoa kepada Allah. Dalam satu riwayat yang lebih terperinci, hujan kemudian turun.

### 1. Riwayat ringkas: Nabi ﷺ mengangkat tangan dan berdoa
- **Hadith number:** Sahih al-Bukhari 932  
- **Narrator:** Narrated Anas  
- **Reference:** Sahih al-Bukhari 932 | In-book reference: Book 11, Hadith 56 | https://sunnah.com/bukhari:932  
- **Source/page:** sahih-bukhari-11-jumuah.md, p.1  

**English translation from the knowledge base:**  
“Narrated Anas: While the Prophet (ﷺ) was delivering the Khutba on a Friday, a man stood up and said, ‘O, Allah’s Apostle! The livestock and the sheep are dying, so pray to Allah for rain.’ So he (the Prophet) raised both his hands and invoked Allah (for it)”  
*(sahih-bukhari-11-jumuah.md, p.1)*

**Exact Arabic text from the knowledge base:**  
حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا حَمَّادُ بْنُ زَيْدٍ، عَنْ عَبْدِ الْعَزِيزِ، عَنْ أَنَسٍ،‏.‏ وَعَنْ يُونُسَ، عَنْ ثَابِتٍ، عَنْ أَنَسٍ، قَالَ بَيْنَمَا النَّبِيُّ صلى الله عليه وسلم يَخْطُبُ يَوْمَ الْجُمُعَةِ إِذْ قَامَ رَجُلٌ فَقَالَ يَا رَسُولَ اللَّهِ، هَلَكَ الْكُرَاعُ، وَهَلَكَ الشَّاءُ، فَادْعُ اللَّهَ أَنْ يَسْقِيَنَا‏.‏ فَمَدَّ يَدَيْهِ وَدَعَا‏.‏  
*(sahih-bukhari-11-jumuah.md, p.1)*

---

### 2. Riwayat lebih terperinci: hujan turun selepas Nabi ﷺ berdoa
- **Hadith number:** Sahih al-Bukhari 933  
- **Narrator:** Narrated Anas bin Malik  
- **Reference:** Sahih al-Bukhari 933 | In-book reference: Book 11, Hadith 57 | https://sunnah.com/bukhari:933  
- **Source/page:** sahih-bukhari-11-jumuah.md, p.1  

**English translation from the knowledge base:**  
“Narrated Anas bin Malik: Once in the lifetime of the Prophet (ﷺ) the people were afflicted with drought (famine). While the Prophet (ﷺ) was delivering the Khutba on a Friday, a Bedouin stood up and said, ‘O, Allah’s Messenger (ﷺ)! Our possessions are being destroyed and the children are hungry; Please invoke Allah (for rain)’. So the Prophet (ﷺ) raised his hands. At that time there was not a trace of cloud in the sky. By Him in Whose Hands my soul is as soon as he lowered his hands, clouds gathered like mountains, and before he got down from the pulpit, I saw the rain falling on the beard of the Prophet. It rained that day, the next day, the third day, the fourth day till the next Friday. The same Bedouin or another man stood up and said, ‘O Allah’s Messenger (ﷺ)! The houses have collapsed, our possessions and livestock have been drowned; Please invoke Allah (to protect us)’. So the Prophet (ﷺ) raised both his hands and said, ‘O Allah! Round about us and not on us’. So, in whatever direction he pointed with his hands, the clouds dispersed and cleared away, and Medina’s (sky) became clear as a hole in between the clouds. The valley of Qanat remained flooded, for one month, none came from outside but talked about the abundant rain”  
*(sahih-bukhari-11-jumuah.md, p.1)*

**Exact Arabic text from the knowledge base:**  
حَدَّثَنَا إِبْرَاهِيمُ بْنُ الْمُنْذِرِ، قَالَ حَدَّثَنَا الْوَلِيدُ، قَالَ حَدَّثَنَا أَبُو عَمْرٍو، قَالَ حَدَّثَنِي إِسْحَاقُ بْنُ عَبْدِ اللَّهِ بْنِ أَبِي طَلْحَةَ، عَنْ أَنَسِ بْنِ مَالِكٍ، قَالَ أَصَابَتِ النَّاسَ سَنَةٌ عَلَى عَهْدِ النَّبِيِّ صلى الله عليه وسلم فَبَيْنَا النَّبِيُّ صلى الله عليه وسلم يَخْطُبُ فِي يَوْمِ جُمُعَةٍ قَامَ أَعْرَابِيٌّ فَقَالَ يَا رَسُولَ اللَّهِ هَلَكَ الْمَالُ وَجَاعَ الْعِيَالُ، فَادْعُ اللَّهَ لَنَا‏.‏ فَرَفَعَ يَدَيْهِ، وَمَا نَرَى فِي السَّمَاءِ قَزَعَةً، فَوَالَّذِي نَفْسِي بِيَدِهِ مَا وَضَعَهَا حَتَّى ثَارَ السَّحَابُ أَمْثَالَ الْجِبَالِ، ثُمَّ لَمْ يَنْزِلْ عَنْ مِنْبَرِهِ حَتَّى رَأَيْتُ الْمَطَرَ يَتَحَادَرُ عَلَى لِحْيَتِهِ صلى الله عليه وسلم فَمُطِرْنَا يَوْمَنَا ذَلِكَ، وَمِنَ الْغَدِ، وَبَعْدَ الْغَدِ وَالَّذِي يَلِيهِ، حَتَّى الْجُمُعَةِ الأُخْرَى، وَقَامَ ذَلِكَ الأَعْرَابِيُّ ـ أَوْ قَالَ غَيْرُهُ ـ فَقَالَ يَا رَسُولَ اللَّهِ، تَهَدَّمَ الْبِنَاءُ وَغَرِقَ الْمَالُ، فَادْعُ اللَّهَ لَنَا‏.‏ فَرَفَعَ يَدَيْهِ، فَقَالَ ‏ "‏ اللَّهُمَّ حَوَالَيْنَا، وَلاَ عَلَيْنَا ‏"‏‏.‏ فَمَا يُشِيرُ بِيَدِهِ إِلَى نَاحِيَةٍ مِنَ السَّحَابِ إِلاَّ انْفَرَجَتْ، وَصَارَتِ الْمَدِينَةُ مِثْلَ الْجَوْبَةِ، وَسَالَ الْوَادِي قَنَاةُ شَهْرًا، وَلَمْ يَجِئْ أَحَدٌ مِنْ نَاحِيَةٍ إِلاَّ حَدَّثَ بِالْجَوْدِ‏.‏  
*(sahih-bukhari-11-jumuah.md, p.1)*

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 12: Fear Prayer)</strong></summary>

**Query:** In Sahih al-Bukhari Book 12 (Fear Prayer / Salat al-Khawf), how did the Prophet lead the Fear Prayer in two groups?

**Agent Response:**

I don’t have that in the knowledge base.

The retrieved passages do not include Sahih al-Bukhari Book 12 (Fear Prayer / Salat al-Khawf). They only include passages from:

- Sahih al-Bukhari, Book 10: Call to Prayers (Kitab al-Adhan), Hadith 701 (Reference: Sahih al-Bukhari 701)
- Sahih al-Bukhari, Book 10: Call to Prayers (Kitab al-Adhan), Hadith 698 (Reference: Sahih al-Bukhari 698)
- Sahih al-Bukhari, Book 9: Times of the Prayers (Kitab Mawaqit as-Salat), Hadith 562 (Reference: Sahih al-Bukhari 562)
- Sahih al-Bukhari, Book 10: Call to Prayers (Kitab al-Adhan), Hadith 717 (Reference: Sahih al-Bukhari 717)
- Sahih al-Bukhari, Book 10: Call to Prayers (Kitab al-Adhan), Hadith 729 (Reference: Sahih al-Bukhari 729)
- Sahih al-Bukhari, Book 10: Call to Prayers (Kitab al-Adhan), Hadith 700 (Reference: Sahih al-Bukhari 700)
- Sahih al-Bukhari, Book 8: Prayers (Kitab as-Salat), Hadith 376 (Reference: Sahih al-Bukhari 376)
- Sahih al-Bukhari, Book 8: Prayers (Kitab as-Salat), Hadith 397 (Reference: Sahih al-Bukhari 397)

</details>
