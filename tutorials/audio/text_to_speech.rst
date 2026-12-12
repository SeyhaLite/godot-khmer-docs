.. _doc_text_to_speech:

អត្ថបទទៅជាសំឡេង (Text to speech)
================================

ការប្រើប្រាស់មូលដ្ឋាន
---------------------

ការប្រើប្រាស់មូលដ្ឋាននៃមុខងារអត្ថបទទៅជាសំឡេង (TTS) ពាក់ព័ន្ធនឹងជំហានធ្វើតែម្តងដូចខាងក្រោម៖

- បើក TTS នៅក្នុង Godot editor សម្រាប់គម្រោងរបស់អ្នក
- សួររកបញ្ជីសំឡេងដែលអាចប្រើបានពីប្រព័ន្ធ
- រក្សាទុក ID នៃសំឡេងដែលអ្នកចង់ប្រើ

តាមលំនាំដើម ការកំណត់កម្រិតគម្រោងរបស់ Godot សម្រាប់អត្ថបទទៅជាសំឡេងត្រូវបានបិទ ដើម្បីជៀសវាងការប្រើប្រាស់ធនធានដែលមិនចាំបាច់។ ដើម្បីបើកវា៖

- ចូលទៅកាន់ **Project > Project Settings**
- ត្រូវប្រាកដថាប៊ូតុងបិទបើក **Advanced Settings** ត្រូវបានបើក
- ចុចលើ **Audio > General**
- ត្រូវប្រាកដថាជម្រើស **Text to Speech** ត្រូវបានធីក
- ចាប់ផ្តើម Godot ឡើងវិញ ប្រសិនបើមានការជូនដំណឹងឱ្យធ្វើដូច្នេះ។

អត្ថបទទៅជាសំឡេងប្រើប្រាស់សំឡេងជាក់លាក់មួយ។ អាស្រ័យលើប្រព័ន្ធរបស់អ្នកប្រើប្រាស់ ពួកគេអាចមានសំឡេងជាច្រើនត្រូវបានដំឡើង។ នៅពេលអ្នកមាន ID សំឡេងហើយ អ្នកអាចប្រើវាដើម្បីនិយាយអត្ថបទមួយចំនួន៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # One-time steps.
    # Pick a voice. Here, we arbitrarily pick the first English voice.
    var voices = DisplayServer.tts_get_voices_for_language("en")
    var voice_id = voices[0]

    # Say "Hello, world!".
    DisplayServer.tts_speak("Hello, world!", voice_id)

    # Say a longer sentence, and then interrupt it.
    # Note that this method is asynchronous: execution proceeds to the next line immediately,
    # before the voice finishes speaking.
    var long_message = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur"
    DisplayServer.tts_speak(long_message, voice_id)

    # Immediately stop the current text mid-sentence and say goodbye instead.
    DisplayServer.tts_stop()
    DisplayServer.tts_speak("Goodbye!", voice_id)

 .. code-tab:: csharp

    // One-time steps.
    // Pick a voice. Here, we arbitrarily pick the first English voice.
    string[] voices = DisplayServer.TtsGetVoicesForLanguage("en");
    string voiceId = voices[0];

    // Say "Hello, world!".
    DisplayServer.TtsSpeak("Hello, world!", voiceId);

    // Say a longer sentence, and then interrupt it.
    // Note that this method is asynchronous: execution proceeds to the next line immediately,
    // before the voice finishes speaking.
    string longMessage = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur";
    DisplayServer.TtsSpeak(longMessage, voiceId);

    // Immediately stop the current text mid-sentence and say goodbye instead.
    DisplayServer.TtsStop();
    DisplayServer.TtsSpeak("Goodbye!", voiceId);


តម្រូវការសម្រាប់ដំណើរការមុខងារ
------------------------------

Godot រួមបញ្ចូលមុខងារអត្ថបទទៅជាសំឡេង។ អ្នកអាចស្វែងរកមុខងារទាំងនេះនៅក្រោម :ref:`ថ្នាក់ DisplayServer <class_DisplayServer>`។

Godot ពឹងផ្អែកលើបណ្ណាល័យប្រព័ន្ធ (system libraries) សម្រាប់មុខងារអត្ថបទទៅជាសំឡេង។ បណ្ណាល័យទាំងនេះត្រូវបានដំឡើងតាមលំនាំដើមនៅលើ Windows, macOS, Web, Android និង iOS ប៉ុន្តែមិនមែននៅលើការចែកចាយ Linux ទាំងអស់នោះទេ។ ប្រសិនបើពួកវាមិនមានទេ មុខងារអត្ថបទទៅជាសំឡេងនឹងមិនដំណើរការឡើយ។ ជាពិសេស វិធីសាស្ត្រ ``tts_get_voices()`` នឹងត្រឡប់បញ្ជីទទេ ដែលបង្ហាញថាមិនមានសំឡេងដែលអាចប្រើបានទេ។

ទាំងអ្នកប្រើប្រាស់ Godot នៅលើ Linux និងអ្នកប្រើប្រាស់ចុងក្រោយនៅលើ Linux ដែលដំណើរការហ្គេម Godot ត្រូវតែធានាថាប្រព័ន្ធរបស់ពួកគេរួមបញ្ចូលបណ្ណាល័យប្រព័ន្ធសម្រាប់អត្ថបទទៅជាសំឡេងដើម្បីឱ្យវាដំណើរការ។ សូមពិនិត្យមើលតារាងខាងក្រោម ឬឯកសារនៃការចែកចាយផ្ទាល់ខ្លួនរបស់អ្នក ដើម្បីកំណត់ថាតើអ្នកត្រូវដំឡើងបណ្ណាល័យអ្វីខ្លះ។

ពាក្យបញ្ជាមួយជួរតាមការចែកចាយ Linux
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

+------------------+-----------------------------------------------------------------------------------------------------------+
| **Arch Linux**   | ::                                                                                                        |
|                  |                                                                                                           |
|                  |     pacman -S speech-dispatcher festival espeakup                                                         |
+------------------+-----------------------------------------------------------------------------------------------------------+

ការដោះស្រាយបញ្ហា
----------------

ប្រសិនបើអ្នកទទួលបានកំហុស ``Invalid get index '0' (on base: 'PackedStringArray').``
សម្រាប់បន្ទាត់ ``var voice_id = voices[0]`` សូមពិនិត្យមើលថាតើមានធាតុណាមួយនៅក្នុង ``voices`` ដែរឬទេ។
ប្រសិនបើមិនមានទេ៖

- អ្នកប្រើប្រាស់ទាំងអស់៖ ត្រូវប្រាកដថាអ្នកបានបើក **Text to Speech** នៅក្នុងការកំណត់គម្រោង (Project Settings)
- អ្នកប្រើប្រាស់ Linux៖ ត្រូវប្រាកដថាអ្នកបានដំឡើងបណ្ណាល័យជាក់លាក់របស់ប្រព័ន្ធសម្រាប់អត្ថបទទៅជាសំឡេង

ការអនុវត្តល្អបំផុត
-------------------

ការអនុវត្តល្អបំផុតសម្រាប់អត្ថបទទៅជាសំឡេង ទាក់ទងនឹងបទពិសោធន៍អ្នកលេងដ៏ល្អបំផុតសម្រាប់អ្នកលេងពិការភ្នែក គឺការបញ្ជូនទិន្នផលទៅកាន់កម្មវិធីអានអេក្រង់ (screen reader) របស់អ្នកលេង។ វិធីនេះរក្សាជម្រើសភាសា ល្បឿន កម្រិតសំឡេង។ល។ ដែលអ្នកប្រើប្រាស់បានកំណត់ ក៏ដូចជាអនុញ្ញាតឱ្យមានមុខងារកម្រិតខ្ពស់ដូចជាការអនុញ្ញាតឱ្យអ្នកលេងរំកិលថយក្រោយ និងទៅមុខតាមអត្ថបទ។ មកទល់ពេលនេះ Godot មិនទាន់ផ្តល់ការរួមបញ្ចូលកម្រិតនេះនៅឡើយទេ។

ជាមួយនឹងស្ថានភាពបច្ចុប្បន្ននៃ API អត្ថបទទៅជាសំឡេងរបស់ Godot ការអនុវត្តល្អបំផុតរួមមាន៖

- អភិវឌ្ឍហ្គេមដោយបើកមុខងារអត្ថបទទៅជាសំឡេង ហើយធានាថាអ្វីៗគ្រប់យ៉ាងស្តាប់ទៅត្រឹមត្រូវ
- អនុញ្ញាតឱ្យអ្នកលេងគ្រប់គ្រងសំឡេងណាមួយដែលត្រូវប្រើ ហើយរក្សាទុកជម្រើសនោះឆ្លងកាត់វគ្គលេងហ្គេម
- អនុញ្ញាតឱ្យអ្នកលេងគ្រប់គ្រងល្បឿននិយាយ ហើយរក្សាទុកជម្រើសនោះឆ្លងកាត់វគ្គលេងហ្គេម

វិធីនេះផ្តល់ឱ្យអ្នកលេងពិការភ្នែករបស់អ្នកនូវភាពបត់បែន និងភាពងាយស្រួលបំផុតនៅពេលមិនប្រើកម្មវិធីអានអេក្រង់ និងកាត់បន្ថយឱកាសនៃការធ្វើឱ្យពួកគេខកចិត្ត និងមានអារម្មណ៍ដាច់ឆ្ងាយ។

ការប្រុងប្រយ័ត្ន និងព័ត៌មានផ្សេងទៀត
------------------------------------

- រំពឹងថាមានការពន្យារពេលនៅពេលអ្នកហៅ :ref:`tts_speak() <class_displayserver_method_tts_speak>` និង
  :ref:`tts_stop() <class_displayserver_method_tts_speak>`។
  រយៈពេលពន្យារពិតប្រាកដប្រែប្រួលអាស្រ័យលើទាំងប្រព័ន្ធប្រតិបត្តិការ និងលក្ខណៈសម្បត្តិម៉ាស៊ីនរបស់អ្នក។
  រឿងនេះសំខាន់ជាពិសេសនៅលើ Android និង Web ដែលសំឡេងមួយចំនួនពឹងផ្អែកលើសេវាកម្មគេហទំព័រ
  ហើយពេលវេលាពិតប្រាកដដើម្បីចាក់សំឡេងអាស្រ័យលើបន្ទុក server, latency បណ្តាញ និងកត្តាផ្សេងៗទៀត។
- អត្ថបទដែលមិនមែនជាភាសាអង់គ្លេសដំណើរការ ប្រសិនបើសំឡេងត្រឹមត្រូវត្រូវបានដំឡើង និងប្រើប្រាស់។ នៅលើ Windows អ្នកអាចមើលការណែនាំនៅក្នុង `អត្ថបទនេះ`_ ដើម្បីបើកសំឡេងភាសាបន្ថែមនៅលើ Windows។
- តួអក្សរដែលមិនមែនជា ASCII ដូចជា umlaut ត្រូវបានបញ្ចេញសំឡេងយ៉ាងត្រឹមត្រូវ ប្រសិនបើអ្នកជ្រើសរើសសំឡេងត្រឹមត្រូវ។
- អ្នកលេងពិការភ្នែកប្រើកម្មវិធីអានអេក្រង់ជាច្រើន រួមមាន JAWS, NVDA, VoiceOver, Narrator និងច្រើនទៀត។
- API អត្ថបទទៅជាសំឡេងរបស់ Windows ជាទូទៅដំណើរការល្អជាងកម្មវិធីសមមូលរបស់វានៅលើប្រព័ន្ធផ្សេងទៀត
  (ឧ. :ref:`tts_stop() <class_displayserver_method_tts_speak>` បន្តដោយ
  :ref:`tts_speak() <class_displayserver_method_tts_speak>` នឹងនិយាយសារថ្មីភ្លាមៗ)។

.. _អត្ថបទនេះ: https://www.ghacks.net/2018/08/11/unlock-all-windows-10-tts-voices-system-wide-to-get-more-of-them/
