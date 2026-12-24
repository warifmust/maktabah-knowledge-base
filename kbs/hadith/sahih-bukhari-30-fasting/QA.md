# QA Report: Sahih al-Bukhari, Book 30 (Fasting / Kitab as-Sawm)

- **KB ID:** `sahih-bukhari-30-fasting` (`v1.0.0`)
- **Date Tested:** 2026-12-19
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-30 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `112 / 112` chunks (`112 / 112` distinct hadiths covering `1891-2007`, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Bedouin asking about compulsory fasting) | What did the bedouin with unkempt hair ask the Prophet (ﷺ) about compulsory fasting, and what did the Prophet (ﷺ) reply? | Sahih al-Bukhari 1891 (`Talha bin 'Ubaidullah`) | ✅ | ✅ | Retrieved 1891 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Fasting is a shield & smell of the fasting person's mouth | What did the Prophet (ﷺ) say about fasting being a shield and the smell of a fasting person's mouth according to Abu Huraira? | Sahih al-Bukhari 1894 / 1904 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1894 and 1904 with verbatim Arabic, English, and citations |
| 3 | Gate of Ar-Raiyan in Paradise | What is the name of the gate in Paradise through which only those who fast will enter on the Day of Resurrection? | Sahih al-Bukhari 1896 (`Sahl`) | ✅ | ✅ | Retrieved 1896 naming Ar-Raiyan with verbatim Arabic and Sunnah.com URL |
| 4 | Not giving up forged speech and evil actions | What did the Prophet (ﷺ) say about someone who fasts but does not give up forged speech and evil actions? | Sahih al-Bukhari 1903 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1903 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 5 | Sighting the crescent moon for Ramadan | What did the Prophet (ﷺ) command regarding sighting the crescent moon to begin and end fasting Ramadan? | Sahih al-Bukhari 1900 / 1906 / 1907 / 1909 (`Ibn 'Umar` / `Abu Huraira`) | ✅ | ✅ | Retrieved 1900, 1906, 1907, and 1909 with full crescent-sighting rules |
| 6 | Blessing in taking Suhur | What did the Prophet (ﷺ) say about taking Suhur according to Anas bin Malik? | Sahih al-Bukhari 1923 (`Anas bin Malik`) | ✅ | ✅ | Retrieved 1923 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 7 | Eating or drinking forgetfully while fasting | What is the ruling if a fasting person eats or drinks forgetfully according to Abu Huraira? | Sahih al-Bukhari 1933 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1933 confirming the fast remains valid and should be completed |
| 8 | End boundary (Fasting on the day of Ashura) | What did Ibn Abbas and Salama bin Al-Akwa' narrate about fasting on the day of Ashura at the end of Book 30? | Sahih al-Bukhari 2006 / 2007 (`Ibn 'Abbas` / `Salama bin Al-Akwa'`) | ✅ | ✅ | Retrieved 2006 and 2007 (last two hadiths in Book 30) with exact narrations |
| 9 | Cross-lingual Malay (Hari-hari dilarang berpuasa) | Menurut Kitab as-Sawm (Book 30) dalam Sahih al-Bukhari, bilakah hari-hari yang dilarang berpuasa seperti dua hari raya? | Sahih al-Bukhari 1990 / 1992 / 1993 / 1984 / 1985 / 1914 | ✅ | ✅ | Answered accurately in Malay citing Eid al-Fitr, Eid al-Adha, Friday alone, and 1-2 days before Ramadan |
| 10 | Out-of-scope grounding (Book 31: Taraweeh) | According to the Book of Praying at Night in Ramadan (Book 31: Taraweeh), how did Umar bin Al-Khattab gather the people behind Ubayy bin Ka'b for Taraweeh prayer? | Out of scope (Book 31 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Bedouin asking about compulsory fasting)</strong></summary>

**Query:** What did the bedouin with unkempt hair ask the Prophet (ﷺ) about compulsory fasting, and what did the Prophet (ﷺ) reply?

**Agent Response:**

According to **Sahih al-Bukhari 1891**, narrated by **Talha bin ‘Ubaidullah**, the bedouin with unkempt hair asked the Prophet (ﷺ) about compulsory fasting, and the Prophet (ﷺ) replied that Ramadan is obligatory, with voluntary fasting being optional.

### The question about fasting

**Arabic:**

> أَخْبِرْنِي مَا فَرَضَ اللَّهُ عَلَىَّ مِنَ الصِّيَامِ

**English translation:**

> “Inform me what Allah has made compulsory for me as regards fasting.”

### The Prophet’s reply

**Arabic:**

> شَهْرَ رَمَضَانَ، إِلاَّ أَنْ تَطَّوَّعَ شَيْئًا

**English translation:**

> “You have to fast during the whole month of Ramadan, unless you want to fast more as Nawafil.”

### Full relevant hadith

**Arabic:**

> حَدَّثَنَا قُتَيْبَةُ بْنُ سَعِيدٍ، حَدَّثَنَا إِسْمَاعِيلُ بْنُ جَعْفَرٍ، عَنْ أَبِي سُهَيْلٍ، عَنْ أَبِيهِ، عَنْ طَلْحَةَ بْنِ عُبَيْدِ اللَّهِ، أَنَّ أَعْرَابِيًّا، جَاءَ إِلَى رَسُولِ اللَّهِ صلى الله عليه وسلم ثَائِرَ الرَّأْسِ فَقَالَ يَا رَسُولَ اللَّهِ أَخْبِرْنِي مَاذَا فَرَضَ اللَّهُ عَلَىَّ مِنَ الصَّلاَةِ فَقَالَ ‏"‏ الصَّلَوَاتِ الْخَمْسَ، إِلاَّ أَنْ تَطَّوَّعَ شَيْئًا ‏"‏‏.‏ فَقَالَ أَخْبِرْنِي مَا فَرَضَ اللَّهُ عَلَىَّ مِنَ الصِّيَامِ فَقَالَ ‏"‏ شَهْرَ رَمَضَانَ، إِلاَّ أَنْ تَطَّوَّعَ شَيْئًا ‏"‏‏.‏ فَقَالَ أَخْبِرْنِي بِمَا فَرَضَ اللَّهُ عَلَىَّ مِنَ الزَّكَاةِ فَقَالَ فَأَخْبَرَهُ رَسُولُ اللَّهِ صلى الله عليه وسلم شَرَائِعَ الإِسْلاَمِ‏.‏ قَالَ وَالَّذِي أَكْرَمَكَ لاَ أَتَطَوَّعُ شَيْئًا، وَلاَ أَنْقُصُ مِمَّا فَرَضَ اللَّهُ عَلَىَّ شَيْئًا‏.‏ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏"‏ أَفْلَحَ إِنْ صَدَقَ، أَوْ دَخَلَ الْجَنَّةَ إِنْ صَدَقَ ‏"‏

**English translation:**

> Narrated Talha bin ‘Ubaidullah:  
> A bedouin with unkempt hair came to Allah’s Messenger (ﷺ) and said, “O Allah’s Messenger (ﷺ)! Inform me what Allah has made compulsory for me as regards the prayers.” He replied: “You have to offer perfectly the five compulsory prayers in a day and night (24 hours), unless you want to pray Nawafil.” The bedouin further asked, “Inform me what Allah has made compulsory for me as regards fasting.” He replied, “You have to fast during the whole month of Ramadan, unless you want to fast more as Nawafil.” The bedouin further asked, “Tell me how much Zakat Allah has enjoined on me.” Thus, Allah’s Messenger (ﷺ) informed him about all the rules (i.e. fundamentals) of Islam. The bedouin then said, “By Him Who has honored you, I will neither perform any Nawafil nor will I decrease what Allah has enjoined on me.” Allah’s Messenger (ﷺ) said, “If he is saying the truth, he will succeed (or he will be granted Paradise).”

**Reference:** Sahih al-Bukhari 1891 | In-book reference: Book 30, Hadith 1 | https://sunnah.com/bukhari:1891 | (sahih-bukhari-30-fasting.md, p.1)

</details>

<details>
<summary><strong>Test 2: Fasting is a shield & smell of the fasting person's mouth</strong></summary>

**Query:** What did the Prophet (ﷺ) say about fasting being a shield and the smell of a fasting person's mouth according to Abu Huraira?

**Agent Response:**

According to Abu Huraira, the Prophet (ﷺ) said that fasting is a shield, that a fasting person should avoid obscene/foolish behavior and quarreling, and that the smell of the mouth of a fasting person is better in Allah’s sight than musk.

**Sahih al-Bukhari 1894**  
**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 1894 | In-book reference: Book 30, Hadith 4 | https://sunnah.com/bukhari:1894  
**Page:** (sahih-bukhari-30-fasting.md, p.1)

**Arabic text:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مَسْلَمَةَ، عَنْ مَالِكٍ، عَنْ أَبِي الزِّنَادِ، عَنِ الأَعْرَجِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ الصِّيَامُ جُنَّةٌ، فَلاَ يَرْفُثْ وَلاَ يَجْهَلْ، وَإِنِ امْرُؤٌ قَاتَلَهُ أَوْ شَاتَمَهُ فَلْيَقُلْ إِنِّي صَائِمٌ‏.‏ مَرَّتَيْنِ، وَالَّذِي نَفْسِي بِيَدِهِ لَخُلُوفُ فَمِ الصَّائِمِ أَطْيَبُ عِنْدَ اللَّهِ تَعَالَى مِنْ رِيحِ الْمِسْكِ، يَتْرُكُ طَعَامَهُ وَشَرَابَهُ وَشَهْوَتَهُ مِنْ أَجْلِي، الصِّيَامُ لِي، وَأَنَا أَجْزِي بِهِ، وَالْحَسَنَةُ بِعَشْرِ أَمْثَالِهَا ‏"‏‏.

**English translation:**  
Narrated Abu Huraira:Allah's Messenger (ﷺ) said, "Fasting is a shield (or a screen or a shelter). So, the person observing fasting should avoid sexual relation with his wife and should not behave foolishly and impudently, and if somebody fights with him or abuses him, he should tell him twice, 'I am fasting." The Prophet (ﷺ) added, "By Him in Whose Hands my soul is, the smell coming out from the mouth of a fasting person is better in the sight of Allah than the smell of musk. (Allah says about the fasting person), 'He has left his food, drink and desires for My sake. The fast is for Me. So I will reward (the fasting person) for it and the reward of good deeds is multiplied ten times

---

**Sahih al-Bukhari 1904**  
**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 1904 | In-book reference: Book 30, Hadith 14 | https://sunnah.com/bukhari:1904  
**Page:** (sahih-bukhari-30-fasting.md, p.1)

**Arabic text:**  
حَدَّثَنَا إِبْرَاهِيمُ بْنُ مُوسَى، أَخْبَرَنَا هِشَامُ بْنُ يُوسُفَ، عَنِ ابْنِ جُرَيْجٍ، قَالَ أَخْبَرَنِي عَطَاءٌ، عَنْ أَبِي صَالِحٍ الزَّيَّاتِ، أَنَّهُ سَمِعَ أَبَا هُرَيْرَةَ ـ رضى الله عنه ـ يَقُولُ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ قَالَ اللَّهُ كُلُّ عَمَلِ ابْنِ آدَمَ لَهُ إِلاَّ الصِّيَامَ، فَإِنَّهُ لِي، وَأَنَا أَجْزِي بِهِ‏.‏ وَالصِّيَامُ جُنَّةٌ، وَإِذَا كَانَ يَوْمُ صَوْمِ أَحَدِكُمْ، فَلاَ يَرْفُثْ وَلاَ يَصْخَبْ، فَإِنْ سَابَّهُ أَحَدٌ، أَوْ قَاتَلَهُ فَلْيَقُلْ إِنِّي امْرُؤٌ صَائِمٌ‏.‏ وَالَّذِي نَفْسُ مُحَمَّدٍ بِيَدِهِ لَخُلُوفُ فَمِ الصَّائِمِ أَطْيَبُ عِنْدَ اللَّهِ مِنْ رِيحِ الْمِسْكِ، لِلصَّائِمِ فَرْحَتَانِ يَفْرَحُهُمَا إِذَا أَفْطَرَ فَرِحَ، وَإِذَا لَقِيَ رَبَّهُ فَرِحَ بِصَوْمِهِ ‏"‏‏.‏

**English translation:**  
Narrated Abu Huraira:Allah's Messenger (ﷺ) said, "Allah said, 'All the deeds of Adam's sons (people) are for them, except fasting which is for Me, and I will give the reward for it.' Fasting is a shield or protection from the fire and from committing sins. If one of you is fasting, he should avoid sexual relation with his wife and quarreling, and if somebody should fight or quarrel with him, he should say, 'I am fasting.' By Him in Whose Hands my soul is' The unpleasant smell coming out from the mouth of a fasting person is better in the sight of Allah than the smell of musk. There are two pleasures for the fasting person, one at the time of breaking his fast, and the other at the time when he will meet his Lord; then he will be pleased because of his fasting

</details>

<details>
<summary><strong>Test 3: Gate of Ar-Raiyan in Paradise</strong></summary>

**Query:** What is the name of the gate in Paradise through which only those who fast will enter on the Day of Resurrection?

**Agent Response:**

The gate is called **Ar-Raiyan** (الرَّيَّان).

**Evidence from Sahih al-Bukhari 1896:**

- **Arabic text:**  
  “إِنَّ فِي الْجَنَّةِ بَابًا يُقَالُ لَهُ الرَّيَّانُ، يَدْخُلُ مِنْهُ الصَّائِمُونَ يَوْمَ الْقِيَامَةِ، لاَ يَدْخُلُ مِنْهُ أَحَدٌ غَيْرُهُمْ يُقَالُ أَيْنَ الصَّائِمُونَ فَيَقُومُونَ، لاَ يَدْخُلُ مِنْهُ أَحَدٌ غَيْرُهُمْ، فَإِذَا دَخَلُوا أُغْلِقَ، فَلَمْ يَدْخُلْ مِنْهُ أَحَدٌ”

- **English translation:**  
  “Narrated Sahl:The Prophet (ﷺ) said, "There is a gate in Paradise called Ar-Raiyan, and those who observe fasts will enter through it on the Day of Resurrection and none except them will enter through it. It will be said, 'Where are those who used to observe fasts?' They will get up, and none except them will enter through it. After their entry the gate will be closed and nobody will enter through it”

- **Narrator:** Sahl  
- **Hadith number:** Sahih al-Bukhari 1896  
- **Reference:** Sahih al-Bukhari 1896 | In-book reference: Book 30, Hadith 6 | https://sunnah.com/bukhari:1896 | sahih-bukhari-30-fasting.md, p.1

</details>

<details>
<summary><strong>Test 4: Not giving up forged speech and evil actions</strong></summary>

**Query:** What did the Prophet (ﷺ) say about someone who fasts but does not give up forged speech and evil actions?

**Agent Response:**

The Prophet (ﷺ) said that whoever fasts but does not give up forged speech and evil actions, Allah is not in need of him leaving his food and drink; the translation explains this as: “Allah will not accept his fasting.”

**Exact Arabic text:**  
حَدَّثَنَا آدَمُ بْنُ أَبِي إِيَاسٍ، حَدَّثَنَا ابْنُ أَبِي ذِئْبٍ، حَدَّثَنَا سَعِيدٌ الْمَقْبُرِيُّ، عَنْ أَبِيهِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ مَنْ لَمْ يَدَعْ قَوْلَ الزُّورِ وَالْعَمَلِ بِهِ فَلَيْسَ لِلَّهِ حَاجَةٌ فِي أَنْ يَدَعَ طَعَامَهُ وَشَرَابَهُ ‏"‏‏.‏  
- **Sahih al-Bukhari 1903**, Book 30 - Fasting, in-book reference: Book 30, Hadith 13, narrator: Abu Huraira, source file/page: **sahih-bukhari-30-fasting.md, p.1**

**English translation:**  
Narrated Abu Huraira: The Prophet (ﷺ) said, “Whoever does not give up forged speech and evil actions, Allah is not in need of his leaving his food and drink (i.e. Allah will not accept his fasting)”  
- **Sahih al-Bukhari 1903**, Book 30 - Fasting, in-book reference: Book 30, Hadith 13, narrator: Abu Huraira, source file/page: **sahih-bukhari-30-fasting.md, p.1**

</details>

<details>
<summary><strong>Test 5: Sighting the crescent moon for Ramadan</strong></summary>

**Query:** What did the Prophet (ﷺ) command regarding sighting the crescent moon to begin and end fasting Ramadan?

**Agent Response:**

Based on the retrieved Sahih al-Bukhari passages, the Prophet (ﷺ) commanded that fasting Ramadan should begin upon sighting the crescent and should end upon sighting the crescent of Shawwal; if the sky is overcast and the crescent cannot be seen, the month should be completed as thirty days or estimation should be used.

1. **Sahih al-Bukhari 1909**  
   **Narrator:** Narrated Abu Huraira  
   **Reference:** Sahih al-Bukhari 1909 | In-book reference: Book 30, Hadith 19 | https://sunnah.com/bukhari:1909  
   **Arabic text:**  
   حَدَّثَنَا آدَمُ، حَدَّثَنَا شُعْبَةُ، حَدَّثَنَا مُحَمَّدُ بْنُ زِيَادٍ، قَالَ سَمِعْتُ أَبَا هُرَيْرَةَ ـ رضى الله عنه ـ يَقُولُ قَالَ النَّبِيُّ صلى الله عليه وسلم أَوْ قَالَ قَالَ أَبُو الْقَاسِمِ صلى الله عليه وسلم ‏ "‏ صُومُوا لِرُؤْيَتِهِ، وَأَفْطِرُوا لِرُؤْيَتِهِ، فَإِنْ غُبِّيَ عَلَيْكُمْ فَأَكْمِلُوا عِدَّةَ شَعْبَانَ ثَلاَثِينَ ‏"‏‏.‏  
   **English translation:**  
   Narrated Abu Huraira:The Prophet (ﷺ) or Abul-Qasim said, "Start fasting on seeing the crescent (of Ramadan), and give up fasting on seeing the crescent (of Shawwal), and if the sky is overcast (and you cannot see it), complete thirty days of Sha'ban  
   **Source page:** (sahih-bukhari-30-fasting.md, p.1)

2. **Sahih al-Bukhari 1900**  
   **Narrator:** Narrated Ibn `Umar  
   **Reference:** Sahih al-Bukhari 1900 | In-book reference: Book 30, Hadith 10 | https://sunnah.com/bukhari:1900  
   **Arabic text:**  
   حَدَّثَنَا يَحْيَى بْنُ بُكَيْرٍ، قَالَ حَدَّثَنِي اللَّيْثُ، عَنْ عُقَيْلٍ، عَنِ ابْنِ شِهَابٍ، قَالَ أَخْبَرَنِي سَالِمٌ، أَنَّ ابْنَ عُمَرَ ـ رضى الله عنهما ـ قَالَ سَمِعْتُ رَسُولَ اللَّهِ صلى الله عليه وسلم يَقُولُ ‏ "‏ إِذَا رَأَيْتُمُوهُ فَصُومُوا، وَإِذَا رَأَيْتُمُوهُ فَأَفْطِرُوا، فَإِنْ غُمَّ عَلَيْكُمْ فَاقْدُرُوا لَهُ ‏"‏‏.‏ وَقَالَ غَيْرُهُ عَنِ اللَّيْثِ حَدَّثَنِي عُقَيْلٌ وَيُونُسُ لِهِلاَلِ رَمَضَانَ‏.‏  
   **English translation:**  
   Narrated Ibn `Umar:I heard Allah's Messenger (ﷺ) saying, "When you see the crescent (of the month of Ramadan), start fasting, and when you see the crescent (of the month of Shawwal), stop fasting; and if the sky is overcast (and you can't see it) then regard the month of Ramadan as of 30 days  
   **Source page:** (sahih-bukhari-30-fasting.md, p.1)

3. **Sahih al-Bukhari 1906**  
   **Narrator:** Narrated `Abdullah bin `Umar  
   **Reference:** Sahih al-Bukhari 1906 | In-book reference: Book 30, Hadith 16 | https://sunnah.com/bukhari:1906  
   **Arabic text:**  
   حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مَسْلَمَةَ، عَنْ مَالِكٍ، عَنْ نَافِعٍ، عَنْ عَبْدِ اللَّهِ بْنِ عُمَرَ ـ رضى الله عنهما ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم ذَكَرَ رَمَضَانَ فَقَالَ ‏ "‏ لاَ تَصُومُوا حَتَّى تَرَوُا الْهِلاَلَ، وَلاَ تُفْطِرُوا حَتَّى تَرَوْهُ، فَإِنْ غُمَّ عَلَيْكُمْ فَاقْدُرُوا لَهُ ‏"‏‏.‏  
   **English translation:**  
   Narrated `Abdullah bin `Umar:Allah's Messenger (ﷺ) mentioned Ramadan and said, "Do not fast unless you see the crescent (of Ramadan), and do not give up fasting till you see the crescent (of Shawwal), but if the sky is overcast (if you cannot see it), then act on estimation (i.e. count Sha'ban as 30 days)  
   **Source page:** (sahih-bukhari-30-fasting.md, p.1)

4. **Sahih al-Bukhari 1907**  
   **Narrator:** Narrated `Abdullah bin `Umar  
   **Reference:** Sahih al-Bukhari 1907 | In-book reference: Book 30, Hadith 17 | https://sunnah.com/bukhari:1907  
   **Arabic text:**  
   حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مَسْلَمَةَ، حَدَّثَنَا مَالِكٌ، عَنْ عَبْدِ اللَّهِ بْنِ دِينَارٍ، عَنْ عَبْدِ اللَّهِ بْنِ عُمَرَ ـ رضى الله عنهما ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ الشَّهْرُ تِسْعٌ وَعِشْرُونَ لَيْلَةً، فَلاَ تَصُومُوا حَتَّى تَرَوْهُ، فَإِنْ غُمَّ عَلَيْكُمْ فَأَكْمِلُوا الْعِدَّةَ ثَلاَثِينَ ‏"‏‏.‏  
   **English translation:**  
   Narrated `Abdullah bin `Umar:Allah's Messenger (ﷺ) said, "The month (can be) 29 nights (i.e. days), and do not fast till you see the moon, and if the sky is overcast, then complete Sha'ban as thirty days  
   **Source page:** (sahih-bukhari-30-fasting.md, p.1)

</details>

<details>
<summary><strong>Test 6: Blessing in taking Suhur</strong></summary>

**Query:** What did the Prophet (ﷺ) say about taking Suhur according to Anas bin Malik?

**Agent Response:**

According to Anas bin Malik, the Prophet (ﷺ) said:

**Arabic text:**  
حَدَّثَنَا آدَمُ بْنُ أَبِي إِيَاسٍ، حَدَّثَنَا شُعْبَةُ، حَدَّثَنَا عَبْدُ الْعَزِيزِ بْنُ صُهَيْبٍ، قَالَ سَمِعْتُ أَنَسَ بْنَ مَالِكٍ ـ رضى الله عنه ـ قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ تَسَحَّرُوا فَإِنَّ فِي السَّحُورِ بَرَكَةً ‏"‏‏.‏

**English translation:**  
Narrated Anas bin Malik: The Prophet (ﷺ) said, "Take Suhur as there is a blessing in it."

**Narrator:** Anas bin Malik  
**Hadith number:** Sahih al-Bukhari 1923  
**Reference:** Sahih al-Bukhari 1923 | In-book reference: Book 30, Hadith 32 | https://sunnah.com/bukhari:1923 | sahih-bukhari-30-fasting.md, p.1

</details>

<details>
<summary><strong>Test 7: Eating or drinking forgetfully while fasting</strong></summary>

**Query:** What is the ruling if a fasting person eats or drinks forgetfully according to Abu Huraira?

**Agent Response:**

According to Abu Huraira, if a fasting person eats or drinks forgetfully, his fast remains valid and he should complete it; what he ate or drank is considered something Allah gave him.

**Hadith text (Arabic):**  
حَدَّثَنَا عَبْدَانُ، أَخْبَرَنَا يَزِيدُ بْنُ زُرَيْعٍ، حَدَّثَنَا هِشَامٌ، حَدَّثَنَا ابْنُ سِيرِينَ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ إِذَا نَسِيَ فَأَكَلَ وَشَرِبَ فَلْيُتِمَّ صَوْمَهُ، فَإِنَّمَا أَطْعَمَهُ اللَّهُ وَسَقَاهُ ‏"‏‏.‏  

**English translation:**  
Narrated Abu Huraira: The Prophet (ﷺ) said, "If somebody eats or drinks forgetfully then he should complete his fast, for what he has eaten or drunk, has been given to him by Allah"

**Narrator:** Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1933  
**In-book reference:** Book 30, Hadith 40  
**Source:** Sahih al-Bukhari, Book 30 - Fasting (كتاب الصوم), sahih-bukhari-30-fasting.md, p.1  
**Link:** https://sunnah.com/bukhari:1933

</details>

<details>
<summary><strong>Test 8: End boundary (Fasting on the day of Ashura)</strong></summary>

**Query:** What did Ibn Abbas and Salama bin Al-Akwa' narrate about fasting on the day of Ashura at the end of Book 30?

**Agent Response:**

In the retrieved passages from the end of **Book 30 - Fasting (كتاب الصوم)**, the narrations are:

---

### 1. Ibn `Abbas’s narration

**Hadith number:** Sahih al-Bukhari 2006  
**In-book reference:** Book 30, Hadith 111  
**Source/page:** `sahih-bukhari-30-fasting.md, p.1`  
**Reference URL:** https://sunnah.com/bukhari:2006  
**Narrator:** Narrated Ibn `Abbas

**English translation:**  
Narrated Ibn `Abbas: I never saw the Prophet (ﷺ) seeking to fast on a day that he favored more than another except this day, the day of 'Ashura', and this month, meaning the month of Ramadan

**Exact Arabic text:**  
حَدَّثَنَا عُبَيْدُ اللَّهِ بْنُ مُوسَى، عَنِ ابْنِ عُيَيْنَةَ، عَنْ عُبَيْدِ اللَّهِ بْنِ أَبِي يَزِيدَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ مَا رَأَيْتُ النَّبِيَّ صلى الله عليه وسلم يَتَحَرَّى صِيَامَ يَوْمٍ فَضَّلَهُ عَلَى غَيْرِهِ، إِلاَّ هَذَا الْيَوْمَ يَوْمَ عَاشُورَاءَ وَهَذَا الشَّهْرَ‏.‏ يَعْنِي شَهْرَ رَمَضَانَ‏.‏

---

### 2. Salama bin Al-Akwa’s narration

**Hadith number:** Sahih al-Bukhari 2007  
**In-book reference:** Book 30, Hadith 112  
**Source/page:** `sahih-bukhari-30-fasting.md, p.1`  
**Reference URL:** https://sunnah.com/bukhari:2007  
**Narrator:** Narrated Salama bin Al-Akwa`

**English translation:**  
Narrated Salama bin Al-Akwa`: The Prophet (ﷺ) ordered a man from the tribe of Bani Aslam to announce amongst the people that whoever had eaten should fast the rest of the day, and whoever had not eaten should continue his fast, as that day was the day of 'Ashura

**Exact Arabic text:**  
حَدَّثَنَا الْمَكِّيُّ بْنُ إِبْرَاهِيمَ، حَدَّثَنَا يَزِيدُ، عَنْ سَلَمَةَ بْنِ الأَكْوَعِ ـ رضى الله عنه ـ قَالَ أَمَرَ النَّبِيُّ صلى الله عليه وسلم رَجُلاً مِنْ أَسْلَمَ أَنْ أَذِّنْ فِي النَّاسِ ‏ "‏ أَنَّ مَنْ كَانَ أَكَلَ فَلْيَصُمْ بَقِيَّةَ يَوْمِهِ، وَمَنْ لَمْ يَكُنْ أَكَلَ فَلْيَصُمْ، فَإِنَّ الْيَوْمَ يَوْمُ عَاشُورَاءَ ‏"‏‏.‏

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay (Hari-hari dilarang berpuasa)</strong></summary>

**Query:** Menurut Kitab as-Sawm (Book 30) dalam Sahih al-Bukhari, bilakah hari-hari yang dilarang berpuasa seperti dua hari raya?

**Agent Response:**

Menurut Kitab as-Sawm (Book 30) dalam Sahih al-Bukhari, hari-hari yang dilarang berpuasa yang disebut sebagai “dua hari raya” adalah:

- `Id ul Fitr / `Id-ul-Fitr (hari raya Fitri), yaitu hari kamu berbuka dari puasa (Sahih al-Bukhari 1993 | In-book reference: Book 30, Hadith 99 | https://sunnah.com/bukhari:1993 | sahih-bukhari-30-fasting.md, p.1; Sahih al-Bukhari 1992 | In-book reference: Book 30, Hadith 98 | https://sunnah.com/bukhari:1992 | sahih-bukhari-30-fasting.md, p.1; Sahih al-Bukhari 1990 | In-book reference: Book 30, Hadith 97 | https://sunnah.com/bukhari:1990 | sahih-bukhari-30-fasting.md, p.1).
- `Id-ul-Adha / an-Nahr (hari raya Kurban), yaitu hari kamu makan daging kurban (Sahih al-Bukhari 1993 | In-book reference: Book 30, Hadith 99 | https://sunnah.com/bukhari:1993 | sahih-bukhari-30-fasting.md, p.1; Sahih al-Bukhari 1992 | In-book reference: Book 30, Hadith 98 | https://sunnah.com/bukhari:1992 | sahih-bukhari-30-fasting.md, p.1; Sahih al-Bukhari 1990 | In-book reference: Book 30, Hadith 97 | https://sunnah.com/bukhari:1990 | sahih-bukhari-30-fasting.md, p.1).

## Dalil dari passages yang tersedia

### 1. Sahih al-Bukhari 1993

**Arabic text:**

> حَدَّثَنَا إِبْرَاهِيمُ بْنُ مُوسَى، أَخْبَرَنَا هِشَامٌ، عَنِ ابْنِ جُرَيْجٍ، قَالَ أَخْبَرَنِي عَمْرُو بْنُ دِينَارٍ، عَنْ عَطَاءِ بْنِ مِينَا، قَالَ سَمِعْتُهُ يُحَدِّثُ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ يُنْهَى عَنْ صِيَامَيْنِ، وَبَيْعَتَيْنِ الْفِطْرِ، وَالنَّحْرِ،، وَالْمُلاَمَسَةِ، وَالْمُنَابَذَةِ،‏.‏

**English translation:**

> Narrated Abu Huraira:Two fasts and two kinds of sale are forbidden: fasting on the day of `Id ul Fitr and `Id-ul-Adha and the kinds of sale called Mulamasa and Munabadha. (These two kinds of sale used to be practiced in the days of Pre-Islamic period of ignorance; Mulamasa means when you touch something displayed for sale you have to buy it; Munabadha means when the seller throws something to you, you have to buy it)

**Narrator:** Narrated Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1993  
**Reference:** Sahih al-Bukhari 1993 | In-book reference: Book 30, Hadith 99 | https://sunnah.com/bukhari:1993  
**Page/source file:** sahih-bukhari-30-fasting.md, p.1

---

### 2. Sahih al-Bukhari 1992

**Arabic text:**

> حَدَّثَنَا مُوسَى بْنُ إِسْمَاعِيلَ، حَدَّثَنَا وُهَيْبٌ، حَدَّثَنَا عَمْرُو بْنُ يَحْيَى، عَنْ أَبِيهِ، عَنْ أَبِي سَعِيدٍ ـ رضى الله عنه ـ قَالَ نَهَى النَّبِيُّ صلى الله عليه وسلم عَنْ صَوْمِ يَوْمِ الْفِطْرِ وَالنَّحْرِ، وَعَنِ الصَّمَّاءِ، وَأَنْ يَحْتَبِيَ الرَّجُلُ فِي ثَوْبٍ وَاحِدٍ‏.‏ وَعَنْ صَلاَةٍ، بَعْدَ الصُّبْحِ وَالْعَصْرِ‏.‏

**English translation:**

> Narrated Abu Sa`id:The Prophet (ﷺ) forbade the fasting of `Id-ul-Fitr and `Id-ul-Adha (two feast days) and also the wearing of As-Samma' (a single garment covering the whole body), and sitting with one's leg drawn up while being wrapped in one garment. He also forbade the prayers after the Fajr (morning) and the `Asr (afternoon) prayers

**Narrator:** Narrated Abu Sa`id  
**Hadith number:** Sahih al-Bukhari 1992  
**Reference:** Sahih al-Bukhari 1992 | In-book reference: Book 30, Hadith 98 | https://sunnah.com/bukhari:1992  
**Page/source file:** sahih-bukhari-30-fasting.md, p.1

---

### 3. Sahih al-Bukhari 1990

**Arabic text:**

> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنِ ابْنِ شِهَابٍ، عَنْ أَبِي عُبَيْدٍ، مَوْلَى ابْنِ أَزْهَرَ قَالَ شَهِدْتُ الْعِيدَ مَعَ عُمَرَ بْنِ الْخَطَّابِ ـ رضى الله عنه ـ فَقَالَ هَذَانِ يَوْمَانِ نَهَى رَسُولُ اللَّهِ صلى الله عليه وسلم عَنْ صِيَامِهِمَا يَوْمُ فِطْرِكُمْ مِنْ صِيَامِكُمْ، وَالْيَوْمُ الآخَرُ تَأْكُلُونَ فِيهِ مِنْ نُسُكِكُمْ‏.‏ قَالَ أَبُو عَبْد اللَّهِ قَالَ ابْنُ عُيَيْنَةَ مَنْ قَالَ مَوْلَى ابْنِ أَزْهَرَ فَقَدْ أَصَابَ وَمَنْ قَالَ مَوْلَى عَبْدِ الرَّحْمَنِ بْنِ عَوْفٍ فَقَدْ أَصَابَ

**English translation:**

> Narrated Abu `Ubaid:(the slave of Ibn Azhar) I witnessed the `Id with `Umar bin Al-Khattab who said, Allah's Messenger (ﷺ) has forbidden people to fast on the day on which you break fasting (the fasts of Ramadan) and the day on which you eat the meat of your sacrifices (the first day of `Id ul Fitr and `Id ul-Adha)

**Narrator:** Narrated Abu `Ubaid  
**Hadith number:** Sahih al-Bukhari 1990  
**Reference:** Sahih al-Bukhari 1990 | In-book reference: Book 30, Hadith 97 | https://sunnah.com/bukhari:1990  
**Page/source file:** sahih-bukhari-30-fasting.md, p.1

---

## Catatan tambahan dari passages lain dalam Book 30

Jika pertanyaan Anda mencakup “hari-hari yang dilarang berpuasa” secara lebih umum dalam passages yang tersedia, passages lain dalam Kitab as-Sawm (Book 30) juga menyebut larangan puasa khusus hari Jumat dan larangan puasa satu/dua hari sebelum Ramadan.

### 1. Sahih al-Bukhari 1984

**Arabic text:**

> حَدَّثَنَا أَبُو عَاصِمٍ، عَنِ ابْنِ جُرَيْجٍ، عَنْ عَبْدِ الْحَمِيدِ بْنِ جُبَيْرٍ، عَنْ مُحَمَّدِ بْنِ عَبَّادٍ، قَالَ سَأَلْتُ جَابِرًا ـ رضى الله عنه ـ نَهَى النَّبِيُّ صلى الله عليه وسلم عَنْ صَوْمِ يَوْمِ الْجُمُعَةِ قَالَ نَعَمْ‏.‏ زَادَ غَيْرُ أَبِي عَاصِمٍ أَنْ يَنْفَرِدَ بِصَوْمٍ‏.‏

**English translation:**

> Narrated Muhammad bin `Abbas:I asked Jabir "Did the Prophet (ﷺ) forbid fasting on Fridays?" He replied, "Yes." (Other narrators added, "If he intends to fast only that day)

**Narrator:** Narrated Muhammad bin `Abbas  
**Hadith number:** Sahih al-Bukhari 1984  
**Reference:** Sahih al-Bukhari 1984 | In-book reference: Book 30, Hadith 91 | https://sunnah.com/bukhari:1984  
**Page/source file:** sahih-bukhari-30-fasting.md, p.1

---

### 2. Sahih al-Bukhari 1985

**Arabic text:**

> حَدَّثَنَا عُمَرُ بْنُ حَفْصِ بْنِ غِيَاثٍ، حَدَّثَنَا أَبِي، حَدَّثَنَا الأَعْمَشُ، حَدَّثَنَا أَبُو صَالِحٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ سَمِعْتُ النَّبِيَّ صلى الله عليه وسلم يَقُولُ ‏ "‏ لاَ يَصُومَنَّ أَحَدُكُمْ يَوْمَ الْجُمُعَةِ، إِلاَّ يَوْمًا قَبْلَهُ أَوْ بَعْدَهُ ‏"‏‏.‏

**English translation:**

> Narrated Abu Huraira:I heard the Prophet (ﷺ) saying, "None of you should fast on Friday unless he fasts a day before or after it

**Narrator:** Narrated Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1985  
**Reference:** Sahih al-Bukhari 1985 | In-book reference: Book 30, Hadith 92 | https://sunnah.com/bukhari:1985  
**Page/source file:** sahih-bukhari-30-fasting.md, p.1

---

### 3. Sahih al-Bukhari 1914

**Arabic text:**

> حَدَّثَنَا مُسْلِمُ بْنُ إِبْرَاهِيمَ، حَدَّثَنَا هِشَامٌ، حَدَّثَنَا يَحْيَى بْنُ أَبِي كَثِيرٍ، عَنْ أَبِي سَلَمَةَ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ لاَ يَتَقَدَّمَنَّ أَحَدُكُمْ رَمَضَانَ بِصَوْمِ يَوْمٍ أَوْ يَوْمَيْنِ، إِلاَّ أَنْ يَكُونَ رَجُلٌ كَانَ يَصُومُ صَوْمَهُ فَلْيَصُمْ ذَلِكَ الْيَوْمَ ‏"‏‏.‏

**English translation:**

> Narrated Abu Huraira:The Prophet (ﷺ) said, "None of you should fast a day or two before the month of Ramadan unless he has the habit of fasting (Nawafil) (and if his fasting coincides with that day) then he can fast that day

**Narrator:** Narrated Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1914  
**Reference:** Sahih al-Bukhari 1914 | In-book reference: Book 30, Hadith 24 | https://sunnah.com/bukhari:1914  
**Page/source file:** sahih-bukhari-30-fasting.md, p.1

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 31: Taraweeh)</strong></summary>

**Query:** According to the Book of Praying at Night in Ramadan (Book 31: Taraweeh), how did Umar bin Al-Khattab gather the people behind Ubayy bin Ka'b for Taraweeh prayer?

**Agent Response:**

I don’t have that in the knowledge base. The retrieved passages do not include any hadith from Book 31 (Taraweeh) about ‘Umar bin Al-Khattab gathering the people behind Ubayy bin Ka‘b for Taraweeh prayer.

</details>
