:article_outdated: True

.. _doc_sync_with_audio:

ធ្វើសមកាលកម្មការលេងហ្គេមជាមួយសំឡេង និងតន្ត្រី
===============================================

សេចក្តីផ្តើម
------------

នៅក្នុងកម្មវិធី ឬហ្គេមណាមួយ ការចាក់សំឡេង និងតន្ត្រីនឹងមានការពន្យារពេលបន្តិចបន្តួច។ សម្រាប់ហ្គេម ការពន្យារពេលនេះជារឿយៗតូចណាស់រហូតដល់មិនបាច់គិត។ បែបផែនសំឡេងនឹងចេញមកពីរបីមិល្លីវិនាទីបន្ទាប់ពីមុខងារ play() ណាមួយត្រូវបានហៅ។ សម្រាប់តន្ត្រី រឿងនេះមិនសំខាន់ទេ ព្រោះនៅក្នុងហ្គេមភាគច្រើនវាមិនមានអន្តរកម្មជាមួយការលេងហ្គេមឡើយ។

ទោះជាយ៉ាងណា សម្រាប់ហ្គេមមួយចំនួន (ជាចម្បង ហ្គេមចង្វាក់ភ្លេង / rhythm games) វាអាចត្រូវការធ្វើសមកាលកម្មសកម្មភាពរបស់អ្នកលេងជាមួយនឹងអ្វីដែលកើតឡើងនៅក្នុងបទចម្រៀង (ជាធម្មតាស្របតាម BPM)។ សម្រាប់ការនេះ ការមានព័ត៌មានកំណត់ពេលវេលាដែលមានភាពជាក់លាក់ជាងមុនសម្រាប់ទីតាំងចាក់ឡើងវិញពិតប្រាកដគឺមានប្រយោជន៍។

ការសម្រេចបាននូវភាពជាក់លាក់នៃពេលវេលាចាក់ឡើងវិញទាបខ្លាំងគឺពិបាក។ នេះគឺដោយសារតែមានកត្តាជាច្រើនកំពុងដំណើរការក្នុងអំឡុងពេលចាក់សំឡេង៖

* សំឡេងត្រូវបានលាយជាបំណែកៗ (chunks) (មិនមែនបន្តបន្ទាប់គ្នាទេ) អាស្រ័យលើទំហំនៃ audio buffers ដែលបានប្រើ (ពិនិត្យមើល latency នៅក្នុងការកំណត់គម្រោង)។
* បំណែកសំឡេងដែលបានលាយរួចមិនត្រូវបានចាក់ភ្លាមៗទេ។
* Graphics APIs បង្ហាញយឺតជាងពីរឬបី frames។
* នៅពេលលេងនៅលើទូរទស្សន៍ ការពន្យារពេលខ្លះអាចត្រូវបានបន្ថែមដោយសារដំណើរការរូបភាព។

វិធីទូទៅបំផុតដើម្បីកាត់បន្ថយ latency គឺត្រូវបង្រួម audio buffers (ម្តងទៀត ដោយកែសម្រួលការកំណត់ latency នៅក្នុងការកំណត់គម្រោង)។ បញ្ហាគឺថា នៅពេល latency តូចពេក ការលាយសំឡេងនឹងត្រូវការ CPU ច្រើនគួរសម។ នេះបង្កើនហានិភ័យនៃការរំលង (សំឡេងផ្ទុះ ឬដាច់ដោយសារ mix callback ត្រូវបានបាត់បង់)។

នេះគឺជាការដោះដូរទូទៅ ដូច្នេះ Godot ភ្ជាប់មកជាមួយការកំណត់លំនាំដើមសមហេតុផលដែលមិនគួរចាំបាច់ត្រូវកែប្រែឡើយ។

បញ្ហានៅទីបំផុត មិនមែនជាការពន្យារពេលបន្តិចបន្តួចនេះទេ ប៉ុន្តែជាការធ្វើសមកាលកម្មក្រាហ្វិក និង
សំឡេងសម្រាប់ហ្គេមដែលត្រូវការវា។ ឧបករណ៍ជំនួយមួយចំនួនមានផ្តល់ជូនដើម្បីទទួលបាន
ពេលវេលាចាក់ឡើងវិញដែលមានភាពជាក់លាក់ជាងមុន។

ការប្រើប្រាស់នាឡិកាប្រព័ន្ធដើម្បីធ្វើសមកាលកម្ម
----------------------------------------------

ដូចដែលបានរៀបរាប់ពីមុន ប្រសិនបើអ្នកហៅ :ref:`AudioStreamPlayer.play()<class_AudioStreamPlayer_method_play>` សំឡេងនឹងមិនចាប់ផ្តើមភ្លាមៗទេ ប៉ុន្តែនៅពេលដែល audio thread ដំណើរការបំណែកបន្ទាប់។

ការពន្យារពេលនេះមិនអាចជៀសវាងបានទេ ប៉ុន្តែវាអាចត្រូវបានប៉ាន់ស្មានដោយការហៅ :ref:`AudioServer.get_time_to_next_mix()<class_AudioServer_method_get_time_to_next_mix>`។

Output latency (អ្វីដែលកើតឡើងបន្ទាប់ពីការលាយ) ក៏អាចត្រូវបានប៉ាន់ស្មានដោយការហៅ :ref:`AudioServer.get_output_latency()<class_AudioServer_method_get_output_latency>`។

បូកទាំងពីរនេះចូលគ្នា នោះវាអាចទាយស្ទើរតែពិតប្រាកដថាពេលណាសំឡេង ឬតន្ត្រីនឹងចាប់ផ្តើមចាក់នៅក្នុងឧបករណ៍បំពងសំឡេងក្នុងអំឡុងពេល *_process()*៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var time_begin
    var time_delay


    func _ready():
        time_begin = Time.get_ticks_usec()
        time_delay = AudioServer.get_time_to_next_mix() + AudioServer.get_output_latency()
        $Player.play()


    func _process(delta):
        # Obtain from ticks.
        var time = (Time.get_ticks_usec() - time_begin) / 1000000.0
        # Compensate for latency.
        time -= time_delay
        # May be below 0 (did not begin yet).
        time = max(0, time)
        print("Time is: ", time)

 .. code-tab:: csharp

    private double _timeBegin;
    private double _timeDelay;

    public override void _Ready()
    {
        _timeBegin = Time.GetTicksUsec();
        _timeDelay = AudioServer.GetTimeToNextMix() + AudioServer.GetOutputLatency();
        GetNode<AudioStreamPlayer>("Player").Play();
    }

    public override void _Process(double delta)
    {
        double time = (Time.GetTicksUsec() - _timeBegin) / 1000000.0d;
        time = Math.Max(0.0d, time - _timeDelay);
        GD.Print(string.Format("Time is: {0}", time));
    }


ទោះជាយ៉ាងណាក៏ដោយ ក្នុងរយៈពេលវែង ដោយសារនាឡិកាផ្នែករឹងសំឡេងមិនដែលស៊ីគ្នាឥតខ្ចោះជាមួយនាឡិកាប្រព័ន្ធទេ ព័ត៌មានពេលវេលានឹងរសាត់ឃ្លាតចេញបន្តិចម្តងៗ។

សម្រាប់ហ្គេមចង្វាក់ភ្លេងដែលបទចម្រៀងចាប់ផ្តើម និងបញ្ចប់បន្ទាប់ពីពីរបីនាទី វិធីសាស្ត្រនេះគឺល្អ (ហើយជាវិធីសាស្ត្រដែលត្រូវបានណែនាំ)។ សម្រាប់ហ្គេមដែលការចាក់ឡើងវិញអាចមានរយៈពេលយូរជាងនេះឆ្ងាយ ហ្គេមនឹងបាត់បង់សមកាលកម្មនៅទីបំផុត ហើយត្រូវការវិធីសាស្ត្រផ្សេង។

ការប្រើប្រាស់នាឡិកាផ្នែករឹងសំឡេងដើម្បីធ្វើសមកាលកម្ម
---------------------------------------------------

ការប្រើប្រាស់ :ref:`AudioStreamPlayer.get_playback_position()<class_AudioStreamPlayer_method_get_playback_position>` ដើម្បីទទួលបានទីតាំងបច្ចុប្បន្នសម្រាប់បទចម្រៀងស្តាប់ទៅល្អឥតខ្ចោះ ប៉ុន្តែវាមិនមានប្រយោជន៍ប៉ុន្មានទេតាមសភាពដើមរបស់វា។ តម្លៃនេះនឹងកើនឡើងជាបំណែកៗ (រាល់ពេលដែល audio callback លាយប្លុកសំឡេងមួយ) ដូច្នេះការហៅជាច្រើនអាចត្រឡប់តម្លៃដដែល។ បន្ថែមលើនេះ តម្លៃនឹងមិនស៊ីគ្នាជាមួយឧបករណ៍បំពងសំឡេងផងដែរ ដោយសារហេតុផលដែលបានរៀបរាប់ពីមុន។

ដើម្បីទូទាត់សងសម្រាប់ទិន្នផលដែល "ជាបំណែកៗ" (chunked) មានមុខងារមួយដែលអាចជួយបានគឺ៖ :ref:`AudioServer.get_time_since_last_mix()<class_AudioServer_method_get_time_since_last_mix>`។


ការបន្ថែមតម្លៃត្រឡប់ពីមុខងារនេះទៅ *get_playback_position()* បង្កើនភាពជាក់លាក់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var time = $Player.get_playback_position() + AudioServer.get_time_since_last_mix()

 .. code-tab:: csharp

    double time = GetNode<AudioStreamPlayer>("Player").GetPlaybackPosition() + AudioServer.GetTimeSinceLastMix();


ដើម្បីបង្កើនភាពជាក់លាក់ ចូរដកព័ត៌មាន latency ចេញ (រយៈពេលដែលត្រូវចំណាយដើម្បីឱ្យសំឡេងត្រូវបានឮបន្ទាប់ពីវាត្រូវបានលាយ)៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var time = $Player.get_playback_position() + AudioServer.get_time_since_last_mix() - AudioServer.get_output_latency()

 .. code-tab:: csharp

    double time = GetNode<AudioStreamPlayer>("Player").GetPlaybackPosition() + AudioServer.GetTimeSinceLastMix() - AudioServer.GetOutputLatency();

លទ្ធផលអាចញ័របន្តិចដោយសាររបៀបដែល threads ច្រើនដំណើរការ។ គ្រាន់តែពិនិត្យមើលថាតម្លៃមិនតិចជាងនៅក្នុង frame មុនទេ (បោះបង់វាចោលប្រសិនបើដូច្នោះ)។ នេះក៏ជាវិធីសាស្ត្រដែលមានភាពជាក់លាក់តិចជាងវិធីមុនដែរ ប៉ុន្តែវានឹងដំណើរការសម្រាប់បទចម្រៀងដែលមានប្រវែងណាមួយ ឬធ្វើសមកាលកម្មអ្វីក៏ដោយ (បែបផែនសំឡេង ជាឧទាហរណ៍) ទៅនឹងតន្ត្រី។

នេះគឺជាកូដដូចគ្នានឹងមុនដោយប្រើវិធីសាស្ត្រនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript


    func _ready():
        $Player.play()


    func _process(delta):
        var time = $Player.get_playback_position() + AudioServer.get_time_since_last_mix()
        # Compensate for output latency.
        time -= AudioServer.get_output_latency()
        print("Time is: ", time)

 .. code-tab:: csharp

    public override void _Ready()
    {
        GetNode<AudioStreamPlayer>("Player").Play();
    }

    public override void _Process(double delta)
    {
        double time = GetNode<AudioStreamPlayer>("Player").GetPlaybackPosition() + AudioServer.GetTimeSinceLastMix();
        // Compensate for output latency.
        time -= AudioServer.GetOutputLatency();
        GD.Print(string.Format("Time is: {0}", time));
    }
