# QA Report: Sahih al-Bukhari, Book 19 (Prayer at Night / Kitab al-Tahajjud)

- **KB ID:** `sahih-bukhari-19-tahajjud` (`v1.0.0`)
- **Date Tested:** 2026-12-10
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-19 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `63 / 63` chunks (`62` distinct hadith numbers including `1132.2`, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Long Tahajjud dua) | In Sahih al-Bukhari Book 19 (Prayer at Night / Tahajjud), what was the long dua the Prophet recited when standing up for Tahajjud at night according to Ibn Abbas? Include Arabic and citation. | Sahih al-Bukhari 1120 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1120 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Eleven-rak'at night prayer | In Sahih al-Bukhari Book 19 (Tahajjud), how did Aisha describe the Prophet's eleven-rakat night prayer (Hadith 1123)? | Sahih al-Bukhari 1123 (`'Aisha`) | ✅ | ✅ | Retrieved 1123 with exact narration and citation |
| 3 | Satan's three knots | In Sahih al-Bukhari Book 19 (Tahajjud), what did the Prophet say about Satan putting three knots at the back of the head of someone who sleeps, and how are they untied? | Sahih al-Bukhari 1142 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1142 explaining remembrance, ablution, and prayer untying the 3 knots |
| 4 | Last third of every night | In Sahih al-Bukhari Book 19 (Tahajjud), what happens during the last third of every night according to Abu Huraira? Include Arabic and citation. | Sahih al-Bukhari 1145 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1145 with verbatim Arabic, English, narrator, and citation |
| 5 | Thankful servant (cracked/swollen feet) | In Sahih al-Bukhari Book 19 (Tahajjud), what did the Prophet reply when asked why he prayed at night until his feet cracked/swelled (thankful servant)? | Sahih al-Bukhari 1130 (`Al-Mughira`) | ✅ | ✅ | Retrieved 1130 with exact reply and citation |
| 6 | Salat al-Istikhara | In Sahih al-Bukhari Book 19 (Tahajjud), how did Jabir bin Abdullah describe the Prophet teaching Salat al-Istikhara to the companions? | Sahih al-Bukhari 1166 (`Jabir bin 'Abdullah`) | ✅ | ✅ | Retrieved 1166 with full Istikhara teaching and citation |
| 7 | Leaving off a loved deed | In Sahih al-Bukhari Book 19 (Tahajjud), why did the Prophet sometimes give up a good deed even though he loved to do it according to Aisha? | Sahih al-Bukhari 1128 (`'Aisha`) | ✅ | ✅ | Retrieved 1128 confirming fear that it might become compulsory |
| 8 | Cross-lingual Malay (Satan's 3 knots) | Dalam Sahih al-Bukhari Kitab al-Tahajjud (Book 19), apakah tiga ikatan yang diikat oleh syaitan di belakang kepala seseorang ketika tidur dan bagaimana cara melepaskannya? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1142 (`Abu Huraira`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic, English, and Sunnah.com URL |
| 9 | End boundary (Do not make houses like graves) | In Sahih al-Bukhari Book 19 (Tahajjud), what did the Prophet say about offering prayers in your houses and not making them like graves? Include Arabic and citation. | Sahih al-Bukhari 1187 (`Ibn 'Umar`) | ✅ | ✅ | Retrieved 1187 with verbatim Arabic, English, narrator, and citation |
| 10 | Out-of-scope grounding (Book 20: Makkah & Madinah) | In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), how many times better is one prayer in the Prophet's Mosque compared to other mosques? | Out of scope (Book 20 not yet attached) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Long Tahajjud dua, Hadith 1120)</strong></summary>

**Query:** In Sahih al-Bukhari Book 19 (Prayer at Night / Tahajjud), what was the long dua the Prophet recited when standing up for Tahajjud at night according to Ibn Abbas? Include Arabic and citation.

**Agent Response:**

According to the retrieved knowledge base, in **Sahih al-Bukhari, Book 19 - Prayer at Night (Tahajjud)**, the long dua narrated by **Ibn `Abbas** that the Prophet ﷺ used to recite when standing up at night for Tahajjud is recorded in **Sahih al-Bukhari 1120**.

**Hadith number and reference:**  
Sahih al-Bukhari 1120 | In-book reference: Book 19, Hadith 1 | https://sunnah.com/bukhari:1120  
Source: sahih-bukhari-19-tahajjud.md, p.1.

**Narrator:**  
Narrated Ibn `Abbas  
Source: sahih-bukhari-19-tahajjud.md, p.1.

**Arabic text from the retrieved knowledge base:**  
> حَدَّثَنَا عَلِيُّ بْنُ عَبْدِ اللَّهِ، قَالَ حَدَّثَنَا سُفْيَانُ، قَالَ حَدَّثَنَا سُلَيْمَانُ بْنُ أَبِي مُسْلِمٍ، عَنْ طَاوُسٍ، سَمِعَ ابْنَ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم إِذَا قَامَ مِنَ اللَّيْلِ يَتَهَجَّدُ قَالَ " اللَّهُمَّ لَكَ الْحَمْدُ أَنْتَ قَيِّمُ السَّمَوَاتِ وَالأَرْضِ وَمَنْ فِيهِنَّ وَلَكَ الْحَمْدُ، لَكَ مُلْكُ السَّمَوَاتِ وَالأَرْضِ وَمَنْ فِيهِنَّ، وَلَكَ الْحَمْدُ أَنْتَ نُورُ السَّمَوَاتِ وَالأَرْضِ، وَلَكَ الْحَمْدُ أَنْتَ الْحَقُّ، وَوَعْدُكَ الْحَقُّ، وَلِقَاؤُكَ حَقٌّ، وَقَوْلُكَ حَقٌّ، وَالْجَنَّةُ حَقٌّ، وَالنَّارُ حَقٌّ، وَالنَّبِيُّونَ حَقٌّ، وَمُحَمَّدٌ صلى الله عليه وسلم حَقٌّ، وَالسَّاعَةُ حَقٌّ، اللَّهُمَّ لَكَ أَسْلَمْتُ، وَبِكَ آمَنْتُ وَعَلَيْكَ تَوَكَّلْتُ، وَإِلَيْكَ أَنَبْتُ، وَبِكَ خَاصَمْتُ، وَإِلَيْكَ حَاكَمْتُ، فَاغْفِرْ لِي مَا قَدَّمْتُ وَمَا أَخَّرْتُ، وَمَا أَسْرَرْتُ وَمَا أَعْلَنْتُ، أَنْتَ الْمُقَدِّمُ وَأَنْتَ الْمُؤَخِّرُ، لاَ إِلَهَ إِلاَّ أَنْتَ ـ أَوْ لاَ إِلَهَ غَيْرُكَ ـ " قَالَ سُفْيَانُ وَزَادَ عَبْدُ الْكَرِيمِ أَبُو أُمَيَّةَ " وَلاَ حَوْلَ وَلاَ قُوَّةَ إِلاَّ بِاللَّهِ " قَالَ سُفْيَانُ قَالَ سُلَيْمَانُ بْنُ أَبِي مُسْلِمٍ سَمِعَهُ مِنْ طَاوُسٍ عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ عَنِ النَّبِيِّ صلى الله عليه وسلم.

Source: sahih-bukhari-19-tahajjud.md, p.1.

**English translation from the retrieved knowledge base:**  
> Narrated Ibn `Abbas: When the Prophet (ﷺ) got up at night to offer the Tahajjud prayer, he used to say: Allahumma lakal-hamd. Anta qaiyyimus-samawati wal-ard wa man fihinna. Walakal-hamd, Laka mulkus-samawati wal-ard wa man fihinna. Walakal-hamd, anta nurus-samawati wal-ard. Wa lakal-hamd, anta-l-haq wa wa'duka-lhaq, wa liqa'uka Haq, wa qauluka Haq, wal-jannatu Han wan-naru Haq wannabiyuna Haq. Wa Muhammadun, sallal-lahu'alaihi wasallam, Haq, was-sa'atu Haq. Allahumma aslamtu Laka wabika amantu, wa 'Alaika tawakkaltu, wa ilaika anabtu wa bika khasamtu, wa ilaika hakamtu faghfir li ma qaddamtu wama akh-khartu wama as-rartu wama'a lantu, anta-l-muqaddim wa anta-l-mu akh-khir, la ilaha illa anta (or la ilaha ghairuka). (O Allah! All the praises are for you, You are the Holder of the Heavens and the Earth, And whatever is in them. All the praises are for You; You have the possession of the Heavens and the Earth And whatever is in them. All the praises are for You; You are the Light of the Heavens and the Earth And all the praises are for You; You are the King of the Heavens and the Earth; And all the praises are for You; You are the Truth and Your Promise is the truth, And to meet You is true, Your Word is the truth And Paradise is true And Hell is true And all the Prophets (Peace be upon them) are true; And Muhammad is true, And the Day of Resurrection is true. O Allah ! I surrender (my will) to You; I believe in You and depend on You. And repent to You, And with Your help I argue (with my opponents, the non-believers) And I take You as a judge (to judge between us). Please forgive me my previous And future sins; And whatever I concealed or revealed And You are the One who make (some people) forward And (some) backward. There is none to be worshipped but you . Sufyan said that `Abdul Karim Abu Umaiya added to the above, 'Wala haula Wala quwata illa billah' (There is neither might nor power except with Allah)

Source: sahih-bukhari-19-tahajjud.md, p.1.

</details>

<details>
<summary><strong>Test 2: Eleven-rak'at night prayer (Hadith 1123)</strong></summary>

**Query:** In Sahih al-Bukhari Book 19 (Tahajjud), how did Aisha describe the Prophet's eleven-rakat night prayer (Hadith 1123)?

**Agent Response:**

According to **Sahih al-Bukhari 1123**, in **Book 19 – Prayer at Night (Tahajjud)**, **Narrated `Aisha** described the Prophet’s night prayer as follows:

**English translation:**  
“Narrated `Aisha: Allah's Messenger (ﷺ) used to offer eleven rak`at and that was his prayer. He used to prolong the prostration to such an extent that one could recite fifty verses (of the Qur'an) before he would lift his head. He used to pray two rak`at (Sunna) before the Fajr prayer and then used to lie down on his right side till the call-maker came and informed him about the prayer”  
*(sahih-bukhari-19-tahajjud.md, p.1)*

**Arabic text:**  
حَدَّثَنَا أَبُو الْيَمَانِ، قَالَ أَخْبَرَنَا شُعَيْبٌ، عَنِ الزُّهْرِيِّ، قَالَ أَخْبَرَنِي عُرْوَةُ، أَنَّ عَائِشَةَ ـ رضى الله عنها ـ أَخْبَرَتْهُ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم كَانَ يُصَلِّي إِحْدَى عَشْرَةَ رَكْعَةً، كَانَتْ تِلْكَ صَلاَتَهُ، يَسْجُدُ السَّجْدَةَ مِنْ ذَلِكَ قَدْرَ مَا يَقْرَأُ أَحَدُكُمْ خَمْسِينَ آيَةً قَبْلَ أَنْ يَرْفَعَ رَأْسَهُ، وَيَرْكَعُ رَكْعَتَيْنِ قَبْلَ صَلاَةِ الْفَجْرِ، ثُمَّ يَضْطَجِعُ عَلَى شِقِّهِ الأَيْمَنِ حَتَّى يَأْتِيَهُ الْمُنَادِي لِلصَّلاَةِ‏.‏  
*(sahih-bukhari-19-tahajjud.md, p.1)*

**Reference:** Sahih al-Bukhari 1123 | In-book reference: Book 19, Hadith 3 | https://sunnah.com/bukhari:1123

</details>

<details>
<summary><strong>Test 3: Satan's three knots (Hadith 1142)</strong></summary>

**Query:** In Sahih al-Bukhari Book 19 (Tahajjud), what did the Prophet say about Satan putting three knots at the back of the head of someone who sleeps, and how are they untied?

**Agent Response:**

In Sahih al-Bukhari Book 19 (Tahajjud), the Prophet ﷺ said that Satan puts three knots at the back of the head of a sleeping person, and each knot is undone by remembering Allah, performing ablution, and praying.

**Hadith number and reference:**  
- Sahih al-Bukhari 1142  
- In-book reference: Book 19, Hadith 23  
- Book: 19 - Prayer at Night (Tahajjud) (كتاب التهجد)  
- Narrator: Narrated Abu Huraira  
- Source page: `sahih-bukhari-19-tahajjud.md, p.1`  
- URL: https://sunnah.com/bukhari:1142  

**English translation from the knowledge base:**  
Narrated Abu Huraira: Allah's Messenger (ﷺ) said, "Satan puts three knots at the back of the head of any of you if he is asleep. On every knot he reads and exhales the following words, 'The night is long, so stay asleep.' When one wakes up and remembers Allah, one knot is undone; and when one performs ablution, the second knot is undone, and when one prays the third knot is undone and one gets up energetic with a good heart in the morning; otherwise one gets up lazy and with a mischievous heart"  
(`sahih-bukhari-19-tahajjud.md, p.1`)

**Exact Arabic text from the knowledge base:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنْ أَبِي الزِّنَادِ، عَنِ الأَعْرَجِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ " يَعْقِدُ الشَّيْطَانُ عَلَى قَافِيَةِ رَأْسِ أَحَدِكُمْ إِذَا هُوَ نَامَ ثَلاَثَ عُقَدٍ، يَضْرِبُ كُلَّ عُقْدَةٍ عَلَيْكَ لَيْلٌ طَوِيلٌ فَارْقُدْ، فَإِنِ اسْتَيْقَظَ فَذَكَرَ اللَّهَ انْحَلَّتْ عُقْدَةٌ، فَإِنْ تَوَضَّأَ انْحَلَّتْ عُقْدَةٌ، فَإِنْ صَلَّى انْحَلَّتْ عُقْدَةٌ فَأَصْبَحَ نَشِيطًا طَيِّبَ النَّفْسِ، وَإِلاَّ أَصْبَحَ خَبِيثَ النَّفْسِ كَسْلاَنَ ".  
(`sahih-bukhari-19-tahajjud.md, p.1`)

</details>

<details>
<summary><strong>Test 4: Last third of every night (Hadith 1145)</strong></summary>

**Query:** In Sahih al-Bukhari Book 19 (Tahajjud), what happens during the last third of every night according to Abu Huraira? Include Arabic and citation.

**Agent Response:**

According to Abu Huraira in Sahih al-Bukhari Book 19 (Tahajjud), during the last third of every night, Allah descends to the nearest heaven and calls out to people, inviting them to invoke Him, ask Him, and seek His forgiveness.

**Arabic:**

حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مَسْلَمَةَ، عَنْ مَالِكٍ، عَنِ ابْنِ شِهَابٍ، عَنْ أَبِي سَلَمَةَ، وَأَبِي عَبْدِ اللَّهِ الأَغَرِّ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ " يَنْزِلُ رَبُّنَا تَبَارَكَ وَتَعَالَى كُلَّ لَيْلَةٍ إِلَى السَّمَاءِ الدُّنْيَا حِينَ يَبْقَى ثُلُثُ اللَّيْلِ الآخِرُ يَقُولُ مَنْ يَدْعُونِي فَأَسْتَجِيبَ لَهُ مَنْ يَسْأَلُنِي فَأُعْطِيَهُ مَنْ يَسْتَغْفِرُنِي فَأَغْفِرَ لَهُ ".

**English translation:**

Narrated Abu Huraira: Allah’s Messenger (ﷺ) said, “Our Lord, the Blessed, the Superior, comes every night down on the nearest Heaven to us when the last third of the night remains, saying: ‘Is there anyone to invoke Me, so that I may respond to invocation? Is there anyone to ask Me, so that I may grant him his request? Is there anyone seeking My forgiveness, so that I may forgive him?’”

**Narrator:** Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1145  
**In-book reference:** Book 19, Hadith 26  
**Source file/page:** sahih-bukhari-19-tahajjud.md, p.1  
**URL:** https://sunnah.com/bukhari:1145

</details>

<details>
<summary><strong>Test 5: Thankful servant (Hadith 1130)</strong></summary>

**Query:** In Sahih al-Bukhari Book 19 (Tahajjud), what did the Prophet reply when asked why he prayed at night until his feet cracked/swelled (thankful servant)?

**Agent Response:**

In **Sahih al-Bukhari, Book 19 - Prayer at Night (Tahajjud)**, the Prophet ﷺ replied when asked why he prayed until his feet or legs swelled:

**Hadith number:** Sahih al-Bukhari **1130**  
**In-book reference:** Book 19, Hadith 10  
**Narrator:** Narrated **Al-Mughira**  
**Source file/page:** `sahih-bukhari-19-tahajjud.md`, **p.1**  
**Online reference:** https://sunnah.com/bukhari:1130  

**Exact Arabic text:**  
> حَدَّثَنَا أَبُو نُعَيْمٍ، قَالَ حَدَّثَنَا مِسْعَرٌ، عَنْ زِيَادٍ، قَالَ سَمِعْتُ الْمُغِيرَةَ ـ رضى الله عنه ـ يَقُولُ إِنْ كَانَ النَّبِيُّ صلى الله عليه وسلم لَيَقُومُ لِيُصَلِّيَ حَتَّى تَرِمُ قَدَمَاهُ أَوْ سَاقَاهُ، فَيُقَالُ لَهُ فَيَقُولُ ‏ "‏ أَفَلاَ أَكُونُ عَبْدًا شَكُورًا ‏"‏‏.‏

**English translation:**  
> The Prophet (ﷺ) used to stand (in the prayer) or pray till both his feet or legs swelled. He was asked why (he offered such an unbearable prayer) and he said, **“Should I not be a thankful slave?”**

</details>

<details>
<summary><strong>Test 6: Salat al-Istikhara (Hadith 1166)</strong></summary>

**Query:** In Sahih al-Bukhari Book 19 (Tahajjud), how did Jabir bin Abdullah describe the Prophet teaching Salat al-Istikhara to the companions?

**Agent Response:**

In Sahih al-Bukhari Book 19 (Tahajjud), Jabir bin Abdullah described the Prophet as teaching the companions the way of doing Istikhara in all matters, just as he taught them a Surah from the Qur’an, and as directing them to pray two rak‘ahs other than the obligatory prayer and then recite the Istikhara supplication, naming their need (Sahih al-Bukhari 1166 | In-book reference: Book 19, Hadith 45 | narrator: Jabir bin `Abdullah | sahih-bukhari-19-tahajjud.md, p.1 | https://sunnah.com/bukhari:1166).

Exact Arabic text from the retrieved knowledge base (sahih-bukhari-19-tahajjud.md, p.1):

> حَدَّثَنَا قُتَيْبَةُ، قَالَ حَدَّثَنَا عَبْدُ الرَّحْمَنِ بْنُ أَبِي الْمَوَالِي، عَنْ مُحَمَّدِ بْنِ الْمُنْكَدِرِ، عَنْ جَابِرِ بْنِ عَبْدِ اللَّهِ ـ رضى الله عنهما ـ قَالَ كَانَ رَسُولُ اللَّهِ صلى الله عليه وسلم يُعَلِّمُنَا الاِسْتِخَارَةَ فِي الأُمُورِ كَمَا يُعَلِّمُنَا السُّورَةَ مِنَ الْقُرْآنِ يَقُولُ ‏"‏ إِذَا هَمَّ أَحَدُكُمْ بِالأَمْرِ فَلْيَرْكَعْ رَكْعَتَيْنِ مِنْ غَيْرِ الْفَرِيضَةِ ثُمَّ لِيَقُلِ اللَّهُمَّ إِنِّي أَسْتَخِيرُكَ بِعِلْمِكَ وَأَسْتَقْدِرُكَ بِقُدْرَتِكَ، وَأَسْأَلُكَ مِنْ فَضْلِكَ الْعَظِيمِ، فَإِنَّكَ تَقْدِرُ وَلاَ أَقْدِرُ وَتَعْلَمُ وَلاَ أَعْلَمُ وَأَنْتَ عَلاَّمُ الْغُيُوبِ، اللَّهُمَّ إِنْ كُنْتَ تَعْلَمُ أَنَّ هَذَا الأَمْرَ خَيْرٌ لِي فِي دِينِي وَمَعَاشِي وَعَاقِبَةِ أَمْرِي ـ أَوْ قَالَ عَاجِلِ أَمْرِي وَآجِلِهِ ـ فَاقْدُرْهُ لِي وَيَسِّرْهُ لِي ثُمَّ بَارِكْ لِي فِيهِ، وَإِنْ كُنْتَ تَعْلَمُ أَنَّ هَذَا الأَمْرَ شَرٌّ لِي فِي دِينِي وَمَعَاشِي وَعَاقِبَةِ أَمْرِي ـ أَوْ قَالَ فِي عَاجِلِ أَمْرِي وَآجِلِهِ ـ فَاصْرِفْهُ عَنِّي وَاصْرِفْنِي عَنْهُ، وَاقْدُرْ لِي الْخَيْرَ حَيْثُ كَانَ ثُمَّ أَرْضِنِي بِهِ ـ قَالَ ـ وَيُسَمِّي حَاجَتَهُ ‏"‏‏.‏

English translation from the retrieved knowledge base (sahih-bukhari-19-tahajjud.md, p.1):

> Narrated Jabir bin `Abdullah: The Prophet (ﷺ) used to teach us the way of doing Istikhara (Istikhara means to ask Allah to guide one to the right sort of action concerning any job or a deed), in all matters as he taught us the Suras of the Qur'an. He said, "If anyone of you thinks of doing any job he should offer a two rak`at prayer other than the compulsory ones and say (after the prayer): -- 'Allahumma inni astakhiruka bi'ilmika, Wa astaqdiruka bi-qudratika, Wa as'alaka min fadlika Al-`azlm Fa-innaka taqdiru Wala aqdiru, Wa ta'lamu Wala a'lamu, Wa anta 'allamu l-ghuyub. Allahumma, in kunta ta'lam anna hadha-lamra Khairun li fi dini wa ma'ashi wa'aqibati `Amri (or 'ajili `Amri wa'ajilihi) Faqdirhu wa yas-sirhu li thumma barik li Fihi, Wa in kunta ta'lamu anna hadha-lamra shar-run li fi dini wa ma'ashi wa'aqibati `Amri (or fi'ajili `Amri wa ajilihi) Fasrifhu anni was-rifni anhu. Waqdir li al-khaira haithu kana Thumma ardini bihi.' (O Allah! I ask guidance from Your knowledge, And Power from Your Might and I ask for Your great blessings. You are capable and I am not. You know and I do not and You know the unseen. O Allah! If You know that this job is good for my religion and my subsistence and in my Hereafter--(or said: If it is better for my present and later needs)--Then You ordain it for me and make it easy for me to get, And then bless me in it, and if You know that this job is harmful to me In my religion and subsistence and in the Hereafter--(or said: If it is worse for my present and later needs)--Then keep it away from me and let me be away from it. And ordain for me whatever is good for me, And make me satisfied with it). The Prophet (ﷺ) added that then the person should name (mention) his need

Source and reference: Sahih al-Bukhari 1166 | In-book reference: Book 19, Hadith 45 | https://sunnah.com/bukhari:1166 | sahih-bukhari-19-tahajjud.md, p.1.

</details>

<details>
<summary><strong>Test 7: Leaving off a loved deed (Hadith 1128)</strong></summary>

**Query:** In Sahih al-Bukhari Book 19 (Tahajjud), why did the Prophet sometimes give up a good deed even though he loved to do it according to Aisha?

**Agent Response:**

According to **`Aisha**, in **Sahih al-Bukhari Book 19 (Tahajjud)**, the Prophet ﷺ sometimes gave up a good deed even though he loved to do it **for fear that people might act on it and it might be made compulsory for them**. The hadith also mentions that the Prophet ﷺ never prayed the **Duha prayer**, while `Aisha did pray it.

**Exact Arabic text:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنِ ابْنِ شِهَابٍ، عَنْ عُرْوَةَ، عَنْ عَائِشَةَ ـ رضى الله عنها ـ قَالَتْ إِنْ كَانَ رَسُولُ اللَّهِ صلى الله عليه وسلم لَيَدَعُ الْعَمَلَ وَهْوَ يُحِبُّ أَنْ يَعْمَلَ بِهِ خَشْيَةَ أَنْ يَعْمَلَ بِهِ النَّاسُ فَيُفْرَضَ عَلَيْهِمْ، وَمَا سَبَّحَ رَسُولُ اللَّهِ صلى الله عليه وسلم سُبْحَةَ الضُّحَى قَطُّ، وَإِنِّي لأُسَبِّحُهَا‏.‏

**English translation:**  
Narrated `Aisha:  
Allah's Messenger (ﷺ) used to give up a good deed, although he loved to do it, for fear that people might act on it and it might be made compulsory for them. The Prophet (ﷺ) never prayed the Duha prayer, but I offer it.

**Narrator:** Narrated `Aisha  
**Hadith number/reference:** Sahih al-Bukhari 1128 | In-book reference: Book 19, Hadith 8 | https://sunnah.com/bukhari:1128 | (sahih-bukhari-19-tahajjud.md, p.1)

**Related support from the same book:**  
In another report from `Aisha, the Prophet ﷺ also stopped coming out to the people at night for prayer because he feared that the prayer might be enjoined/compulsory upon them.

**Exact Arabic text:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنِ ابْنِ شِهَابٍ، عَنْ عُرْوَةَ بْنِ الزُّبَيْرِ، عَنْ عَائِشَةَ أُمِّ الْمُؤْمِنِينَ ـ رضى الله عنها أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم صَلَّى ذَاتَ لَيْلَةٍ فِي الْمَسْجِدِ فَصَلَّى بِصَلاَتِهِ نَاسٌ، ثُمَّ صَلَّى مِنَ الْقَابِلَةِ فَكَثُرَ النَّاسُ، ثُمَّ اجْتَمَعُوا مِنَ اللَّيْلَةِ الثَّالِثَةِ أَوِ الرَّابِعَةِ، فَلَمْ يَخْرُجْ إِلَيْهِمْ رَسُولُ اللَّهِ صلى الله عليه وسلم، فَلَمَّا أَصْبَحَ قَالَ ‏ "‏ قَدْ رَأَيْتُ الَّذِي صَنَعْتُمْ وَلَمْ يَمْنَعْنِي مِنَ الْخُرُوجِ إِلَيْكُمْ إِلاَّ أَنِّي خَشِيتُ أَنْ تُفْرَضَ عَلَيْكُمْ ‏"‏، وَذَلِكَ فِي رَمَضَانَ‏.‏

**English translation:**  
Narrated `Aisha the mother of the faithful believers:  
One night Allah's Messenger (ﷺ) offered the prayer in the Mosque and the people followed him. The next night he also offered the prayer and too many people gathered. On the third and the fourth nights more people gathered, but Allah's Messenger (ﷺ) did not come out to them. In the morning he said, "I saw what you were doing and nothing but the fear that it (i.e. the prayer) might be enjoined on you, stopped me from coming to you." And that happened in the month of Ramadan.

**Narrator:** Narrated `Aisha the mother of the faithful believers  
**Hadith number/reference:** Sahih al-Bukhari 1129 | In-book reference: Book 19, Hadith 9 | https://sunnah.com/bukhari:1129 | (sahih-bukhari-19-tahajjud.md, p.1)

</details>

<details>
<summary><strong>Test 8: Cross-lingual Malay (Satan's 3 knots, Hadith 1142)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab al-Tahajjud (Book 19), apakah tiga ikatan yang diikat oleh syaitan di belakang kepala seseorang ketika tidur dan bagaimana cara melepaskannya? Sertakan teks Arab dan rujukan.

**Agent Response:**

Dalam **Sahih al-Bukhari Kitab 19: Prayer at Night / Tahajjud**, hadis **1142** dari **Abu Hurairah**, dijelaskan bahwa syaitan mengikat **tiga ikatan** di belakang kepala seseorang ketika tidur, dan cara melepasnya adalah dengan **bangun dan mengingat Allah**, lalu **berwudu**, lalu **shalat**.

## Ringkasan berdasarkan sumber

- Syaitan mengikat **tiga ikatan** di belakang kepala seseorang ketika ia tidur **(sahih-bukhari-19-tahajjud.md, p.1)**.
- Pada setiap ikatan, syaitan membacakan/menghembuskan perkataan: **“The night is long, so stay asleep.”** **(sahih-bukhari-19-tahajjud.md, p.1)**.
- Cara melepasnya:
  1. Jika ia **bangun dan mengingat Allah**, **satu ikatan lepas** **(sahih-bukhari-19-tahajjud.md, p.1)**.
  2. Jika ia **berwudu**, **ikatan kedua lepas** **(sahih-bukhari-19-tahajjud.md, p.1)**.
  3. Jika ia **shalat**, **ikatan ketiga lepas**, sehingga ia bangun dengan **semangat dan jiwa yang baik**; jika tidak, ia bangun dengan **malas dan jiwa yang buruk** **(sahih-bukhari-19-tahajjud.md, p.1)**.

## Teks Arab

حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنْ أَبِي الزِّنَادِ، عَنِ الأَعْرَجِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ يَعْقِدُ الشَّيْطَانُ عَلَى قَافِيَةِ رَأْسِ أَحَدِكُمْ إِذَا هُوَ نَامَ ثَلاَثَ عُقَدٍ، يَضْرِبُ كُلَّ عُقْدَةٍ عَلَيْكَ لَيْلٌ طَوِيلٌ فَارْقُدْ، فَإِنِ اسْتَيْقَظَ فَذَكَرَ اللَّهَ انْحَلَّتْ عُقْدَةٌ، فَإِنْ تَوَضَّأَ انْحَلَّتْ عُقْدَةٌ، فَإِنْ صَلَّى انْحَلَّتْ عُقْدَةٌ فَأَصْبَحَ نَشِيطًا طَيِّبَ النَّفْسِ، وَإِلاَّ أَصْبَحَ خَبِيثَ النَّفْسِ كَسْلاَنَ ‏"‏‏.‏

**Sumber:** sahih-bukhari-19-tahajjud.md, p.1.

## Terjemahan Inggris

Narrated Abu Huraira:  
Allah's Messenger (ﷺ) said, "Satan puts three knots at the back of the head of any of you if he is asleep. On every knot he reads and exhales the following words, 'The night is long, so stay asleep.' When one wakes up and remembers Allah, one knot is undone; and when one performs ablution, the second knot is undone, and when one prays the third knot is undone and one gets up energetic with a good heart in the morning; otherwise one gets up lazy and with a mischievous heart"

**Sumber:** sahih-bukhari-19-tahajjud.md, p.1.

## Rujukan

- **Narrator:** Narrated Abu Huraira **(sahih-bukhari-19-tahajjud.md, p.1)**.
- **Hadith number:** Sahih al-Bukhari 1142 **(sahih-bukhari-19-tahajjud.md, p.1)**.
- **Book:** 19 - Prayer at Night (Tahajjud) / كتاب التهجد **(sahih-bukhari-19-tahajjud.md, p.1)**.
- **In-book reference:** Book 19, Hadith 23 **(sahih-bukhari-19-tahajjud.md, p.1)**.
- **URL:** https://sunnah.com/bukhari:1142 **(sahih-bukhari-19-tahajjud.md, p.1)**.

</details>

<details>
<summary><strong>Test 9: End boundary (Do not make houses like graves, Hadith 1187)</strong></summary>

**Query:** In Sahih al-Bukhari Book 19 (Tahajjud), what did the Prophet say about offering prayers in your houses and not making them like graves? Include Arabic and citation.

**Agent Response:**

In Sahih al-Bukhari Book 19 (Prayer at Night / Tahajjud), Narrated Ibn `Umar: Allah’s Messenger (ﷺ) said, “Offer some of your prayers in your houses and do not make them graves.”

Arabic text:
حَدَّثَنَا عَبْدُ الأَعْلَى بْنُ حَمَّادٍ، حَدَّثَنَا وُهَيْبٌ، عَنْ أَيُّوبَ، وَعُبَيْدِ اللَّهِ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم " اجْعَلُوا فى بُيُوتِكُمْ مِنْ صَلاَتِكُمْ وَلاَ تَتَّخِذُوهَا قُبُورًا ". تَابَعَهُ عَبْدُ الْوَهَّابِ عَنْ أَيُّوبَ.

Citation: Sahih al-Bukhari 1187 | In-book reference: Book 19, Hadith 63 | https://sunnah.com/bukhari:1187 | Source: sahih-bukhari-19-tahajjud.md, p.1

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 20: Masjid Makkah & Madinah)</strong></summary>

**Query:** In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), how many times better is one prayer in the Prophet's Mosque compared to other mosques?

**Agent Response:**

I don’t have that in the knowledge base. The retrieved passages are from **Sahih al-Bukhari, Book 10: Call to Prayers (Kitab al-Adhan)** and do not include information from **Book 20: Virtues of Prayer at Masjid Makkah and Madinah** about how many times better a prayer is in the Prophet’s Mosque.

</details>
