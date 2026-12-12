.. _doc_custom_audiostreams:

AudioStreams ផ្ទាល់ខ្លួន
========================

សេចក្តីផ្តើម
------------

AudioStream គឺជា class មូលដ្ឋាននៃ object បញ្ចេញសំឡេងទាំងអស់។
AudioStreamPlayer ភ្ជាប់ទៅនឹង AudioStream ដើម្បីបញ្ចេញទិន្នន័យ PCM
ទៅក្នុង AudioServer ដែលគ្រប់គ្រង audio drivers។

ធនធានសំឡេង (audio resources) ទាំងអស់ត្រូវការ class ផ្អែកលើសំឡេងចំនួនពីរ៖ AudioStream
និង AudioStreamPlayback។ ក្នុងនាមជាកន្លែងផ្ទុកទិន្នន័យ AudioStream ផ្ទុក
ធនធាន និងបង្ហាញខ្លួនវាទៅកាន់ GDScript។ AudioStream យោងទៅកាន់
AudioStreamPlayback ផ្ទាល់ខ្លួនខាងក្នុងរបស់វា ដែលបកប្រែ
AudioStream ទៅជាទិន្នន័យ PCM។

មគ្គុទ្ទេសក៍នេះសន្មត់ថាអ្នកអានដឹងពីរបៀបបង្កើតម៉ូឌុល C++។ ប្រសិនបើមិនទាន់ដឹងទេ សូមយោងទៅលើមគ្គុទ្ទេសក៍នេះ
:ref:`doc_custom_modules_in_cpp`។

ឯកសារយោង៖
~~~~~~~~~~

-  `servers/audio/audio_stream.h <https://github.com/godotengine/godot/blob/master/servers/audio/audio_stream.h>`__
-  `scene/audio/audio_stream_player.cpp <https://github.com/godotengine/godot/blob/master/scene/audio/audio_stream_player.cpp>`__

ប្រើសម្រាប់អ្វី?
----------------

- ការភ្ជាប់ libraries ខាងក្រៅ (ដូចជា Wwise, FMOD ជាដើម)។
- ការបន្ថែម audio queues ផ្ទាល់ខ្លួន
- ការបន្ថែមការគាំទ្រសម្រាប់ទម្រង់សំឡេងបន្ថែមទៀត

ការបង្កើត AudioStream
---------------------

AudioStream មានសមាសធាតុចំនួនបី៖ កន្លែងផ្ទុកទិន្នន័យ ឈ្មោះ stream
និងកម្មវិធីបង្កើត friend class នៃ AudioStreamPlayback។ ទិន្នន័យសំឡេងអាចត្រូវបាន
ផ្ទុកតាមវិធីជាច្រើន ដូចជាតាមរយៈ internal counter សម្រាប់ឧបករណ៍បង្កើតសំឡេង (tone generator),
internal/external buffer ឬការយោងឯកសារ (file reference)។

AudioStreams មួយចំនួនត្រូវតែគ្មានស្ថានភាព (stateless) ដូចជា objects ដែលផ្ទុកចេញពី
ResourceLoader។ ResourceLoader ផ្ទុកតែម្តងប៉ុណ្ណោះ ហើយយោងទៅលើ object ដដែល
ដោយមិនគិតថាតើ ``load`` ត្រូវបានហៅប៉ុន្មានដងលើធនធានជាក់លាក់មួយឡើយ។
ដូច្នេះហើយ ស្ថានភាពនៃការចាក់សំឡេង (playback state) ត្រូវតែស្ថិតនៅដោយឡែកក្នុង AudioStreamPlayback។

.. code-block:: cpp
    :caption: audiostream_mytone.h

    #pragma once

    #include "servers/audio/audio_stream.h"

    class AudioStreamMyTone : public AudioStream {
        GDCLASS(AudioStreamMyTone, AudioStream)

    private:
        friend class AudioStreamPlaybackMyTone;

    public:
        virtual Ref<AudioStreamPlayback> instantiate_playback() override;
        virtual String get_stream_name() const override;

        virtual double get_length() const override { return 0.0; }

        virtual void get_parameter_list(List<Parameter> *r_parameters) override;

    protected:
        static void _bind_methods();
    };


.. code-block:: cpp
    :caption: audiostream_mytone.cpp

    #include "audiostream_mytone.h"

    #include "audiostream_playback_mytone.h"

    Ref<AudioStreamPlayback> AudioStreamMyTone::instantiate_playback() {
        Ref<AudioStreamPlaybackMyTone> playback;
        playback.instantiate();
        playback->base = Ref<AudioStreamMyTone>(this);
        playback->init();
        return playback;
    }

    String AudioStreamMyTone::get_stream_name() const {
        return "MyTone";
    }

    void AudioStreamMyTone::get_parameter_list(List<Parameter> *r_parameters) {
        r_parameters->push_back(Parameter(PropertyInfo(Variant::FLOAT, "Frequency", PROPERTY_HINT_RANGE, "44.0, 16000.0"), "220.0"));
    }

    void AudioStreamMyTone::_bind_methods() {}

ឯកសារយោង៖
~~~~~~~~~~

-  `servers/audio/audio_stream.h <https://github.com/godotengine/godot/blob/master/servers/audio/audio_stream.h>`__


ការបង្កើត AudioStreamPlayback
-----------------------------

AudioStreamPlayer ប្រើប្រាស់ callback ``mix`` ដើម្បីទទួលបានទិន្នន័យ PCM។ Callback ត្រូវតែត្រូវគ្នានឹង sample rate និងបំពេញ buffer។

ដោយសារ AudioStreamPlayback ត្រូវបានគ្រប់គ្រងដោយ audio thread ការប្រើប្រាស់ i/o និង dynamic memory allocation ត្រូវបានហាមឃាត់។

.. code-block:: cpp
    :caption: audiostream_playback_mytone.h

    #pragma once

    #include "servers/audio/audio_stream.h"

    class AudioStreamMyTone;

    class AudioStreamPlaybackMyTone : public AudioStreamPlayback {
        GDCLASS(AudioStreamPlaybackMyTone, AudioStreamPlayback)
        friend AudioStreamMyTone;

    private:
        Ref<AudioStreamMyTone> base;
        double pos = 0.0;
        float freq_hz = 220.0f;
        bool active = false;

    public:
        virtual ~AudioStreamPlaybackMyTone() = default;

        virtual void start(double p_from_pos = 0.0) override;
        virtual void stop() override;
        virtual bool is_playing() const override;

        virtual int get_loop_count() const override;

        virtual double get_playback_position() const override;
        virtual void seek(double p_time) override;

        virtual int mix(AudioFrame *p_buffer, float p_rate_scale, int p_frames) override;

        virtual void set_parameter(const StringName &p_name, const Variant &p_value) override;
        virtual Variant get_parameter(const StringName &p_name) const override;

    protected:
        void reset();
        bool init();

        void generate(AudioFrame *pcm_buf, int size);

        void set_freq(float value);
        float get_freq() const;

        static void _bind_methods();
    };

.. code-block:: cpp
    :caption: audiostream_playback_mytone.cpp

    #include "audiostream_playback_mytone.h"

    #include <core/math/math_funcs.h>
    #include <core/object/class_db.h>
    #include <servers/audio/audio_server.h>

    void AudioStreamPlaybackMyTone::start(double p_from_pos) {
        active = true;
    }

    void AudioStreamPlaybackMyTone::stop() {
        active = false;
    }

    bool AudioStreamPlaybackMyTone::is_playing() const {
        return active;
    }

    int AudioStreamPlaybackMyTone::get_loop_count() const {
        return 0;
    }

    double AudioStreamPlaybackMyTone::get_playback_position() const {
        return 0.0;
    }

    void AudioStreamPlaybackMyTone::seek(double p_time) {
        if (p_time < 0) {
            p_time = 0;
        }

        const float mix_rate = AudioServer::get_singleton()->get_mix_rate();
        pos = p_time * mix_rate;
    }

    int AudioStreamPlaybackMyTone::mix(AudioFrame *p_buffer, float p_rate, int p_frames) {
        ERR_FAIL_COND_V(!is_playing(), 0);
        if (!is_playing()) {
            return 0;
        }

        generate(p_buffer, p_frames);
        return p_frames;
    }

    void AudioStreamPlaybackMyTone::set_parameter(const StringName &p_name, const Variant &p_value) {
        if (p_name == SNAME("Frequency")) {
            const float value = p_value;
            set_freq(value);
        }
    }

    Variant AudioStreamPlaybackMyTone::get_parameter(const StringName &p_name) const {
        if (p_name == SNAME("Frequency")) {
            return Variant(get_freq());
        }
        ERR_FAIL_COND_V(true, Variant());
        return Variant{};
    }

    void AudioStreamPlaybackMyTone::reset() {
        seek(0.0);
    }

    bool AudioStreamPlaybackMyTone::init() {
        reset();
        return true;
    }

    void AudioStreamPlaybackMyTone::generate(AudioFrame *pcm_buf, int size) {
        if (!active) {
            return;
        }
        const float mix_rate = AudioServer::get_singleton()->get_mix_rate();
        for (int i = 0; i < size; i++) {
            const float sample = 32767.0f * Math::sin(2.0f * Math::PI * float(pos + i) / (mix_rate / freq_hz));
            pcm_buf[i].left = sample;
            pcm_buf[i].right = sample;
        }
        pos += size;
    }

    void AudioStreamPlaybackMyTone::set_freq(float value) {
        freq_hz = CLAMP(value, 44.0f, 16000.0f);
    }

    float AudioStreamPlaybackMyTone::get_freq() const {
        return freq_hz;
    }

    void AudioStreamPlaybackMyTone::_bind_methods() {
        ClassDB::bind_method(D_METHOD("reset"), &AudioStreamPlaybackMyTone::reset);
        ClassDB::bind_method(D_METHOD("set_freq", "value"), &AudioStreamPlaybackMyTone::set_freq);
        ClassDB::bind_method(D_METHOD("get_freq"), &AudioStreamPlaybackMyTone::get_freq);
    }

ការប្រើប្រាស់
~~~~~~~~~~~~~

Methods ``set_freq`` និង ``get_freq`` អនុញ្ញាតឱ្យផ្លាស់ប្តូរប៉ារ៉ាម៉ែត្រប្រេកង់ដោយផ្ទាល់។
ប៉ុន្តែគេក៏អាចប្រើវិធីទូទៅជាងនេះដើម្បីគ្រប់គ្រងប៉ារ៉ាម៉ែត្រដោយផ្អែកលើលក្ខណៈសម្បត្តិ (properties) តាមរយៈ ``get/set("parameters/Frequency")`` ផងដែរ។

.. code-block:: gdscript
    :caption: audiostream_player_mytone.gd

    extends AudioStreamPlayer3D

    var control: float = 0.0


    func _input(event):
        if event.is_action_pressed("play"):
            if is_playing():
                stop()
            else:
                play()
                control = get_stream_playback().get_freq()
                # Parameter equivalent:
                # control = get("parameters/Frequency") as float
                print(control)

        if event.is_action_pressed("up"):
            control *= 1.1
            set_freq(control)
            print(control)

        if event.is_action_pressed("down"):
            control *= 0.9
            set_freq(control)
            print(control)


    func set_freq(value):
        var stream_playback = get_stream_playback()
        if stream_playback:
            stream_playback.set_freq(control)
        # Parameter equivalent:
        #set("parameters/Frequency", control)

ការ Resampling
~~~~~~~~~~~~~~

បច្ចុប្បន្ន AudioServer របស់ Godot ប្រើប្រាស់ sample rate 44100 Hz។ នៅពេលដែលត្រូវការ sample rates ផ្សេងទៀត
ដូចជា 48000 សូមផ្តល់ឱ្យវាមួយ ឬប្រើ AudioStreamPlaybackResampled។
Godot ផ្តល់នូវ cubic interpolation សម្រាប់ audio resampling។

ជំនួសឱ្យការ overload ``mix``, AudioStreamPlaybackResampled ប្រើ ``_mix_internal`` ដើម្បី
សួររក AudioFrames និង ``get_stream_sampling_rate`` ដើម្បីសួររក mix rate បច្ចុប្បន្ន។

ឯកសារយោង៖
~~~~~~~~~~
-  `core/math/audio_frame.h <https://github.com/godotengine/godot/blob/master/core/math/audio_frame.h>`__
-  `servers/audio/audio_stream.h <https://github.com/godotengine/godot/blob/master/servers/audio/audio_stream.h>`__
-  `scene/audio/audio_stream_player.cpp <https://github.com/godotengine/godot/blob/master/scene/audio/audio_stream_player.cpp>`__
