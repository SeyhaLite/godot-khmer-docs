.. _doc_compiling_for_linuxbsd:

ការចងក្រងសម្រាប់ Linux, \*BSD
=============================

.. highlight:: shell

.. seealso::

    ទំព័រនេះពិពណ៌នាអំពីរបៀបចងក្រងកម្មវិធីកែសម្រួល Linux និងឯកសារគោល (binaries) សម្រាប់គំរូនាំចេញពីកូដប្រភព។
    ប្រសិនបើអ្នកកំពុងស្វែងរកវិធីនាំចេញគម្រោងរបស់អ្នកទៅ Linux វិញ សូមអាន :ref:`doc_exporting_for_linux`។

តម្រូវការ
---------

សម្រាប់ការចងក្រងនៅក្រោម Linux ឬប្រព័ន្ធ Unix ផ្សេងទៀត តម្រូវឱ្យមានដូចខាងក្រោម៖

- GCC 9+ ឬ Clang 6+។
- `Python 3.10+ <https://www.python.org/downloads/>`_។

  - ប្រសិនបើប្រើ Python 3.10 ដល់ 3.13 សូមដំណើរការ ``pip install --user zstandard`` ផងដែរ ដើម្បីដំឡើងការគាំទ្រ Zstandard សម្រាប់ Python។
    ជំហាននេះមិនចាំបាច់ទេនៅលើ Python 3.14 និងកំណែខ្ពស់ជាងនេះ ដែលមានភ្ជាប់មកជាមួយការគាំទ្រ Zstandard តាមលំនាំដើម។

- ប្រព័ន្ធបង្កើត (build system) `SCons 4.4+ <https://scons.org/pages/download.html>`_។
- pkg-config (ប្រើដើម្បីរកមើលបណ្ណាល័យអភិវឌ្ឍន៍ដែលមានរាយខាងក្រោម)។
- បណ្ណាល័យអភិវឌ្ឍន៍ (Development libraries)៖

  - X11, Xcursor, Xinerama, Xi និង XRandR។
  - Wayland និង wayland-scanner។
  - Mesa។
  - ALSA។
  - PulseAudio។

- *ស្រេចចិត្ត* - libudev (បង្កើតជាមួយ ``udev=yes``)។

.. seealso::

    ដើម្បីទទួលបានកូដប្រភព Godot សម្រាប់ការចងក្រង សូមមើល :ref:`doc_getting_source`។

    សម្រាប់ទិដ្ឋភាពទូទៅនៃការប្រើប្រាស់ SCons សម្រាប់ Godot សូមមើល :ref:`doc_introduction_to_the_buildsystem`។

.. _doc_compiling_for_linuxbsd_oneliners:

ពាក្យបញ្ជាមួយបន្ទាត់សម្រាប់ Distro នីមួយៗ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. tabs::

    .. tab:: Alpine Linux

        ::

            apk add \
              scons \
              pkgconf \
              gcc \
              g++ \
              libx11-dev \
              libxcursor-dev \
              libxinerama-dev \
              libxi-dev \
              libxrandr-dev \
              mesa-dev \
              eudev-dev \
              alsa-lib-dev \
              pulseaudio-dev

    .. tab:: Arch Linux

        ::

            pacman -Sy --noconfirm --needed \
              scons \
              pkgconf \
              gcc \
              libxcursor \
              libxinerama \
              libxi \
              libxrandr \
              wayland-utils \
              mesa \
              glu \
              libglvnd \
              alsa-lib \
              pulseaudio

    .. tab:: Debian/Ubuntu

        ::

            sudo apt-get update
            sudo apt-get install -y \
              build-essential \
              scons \
              pkg-config \
              libx11-dev \
              libxcursor-dev \
              libxinerama-dev \
              libgl1-mesa-dev \
              libglu1-mesa-dev \
              libasound2-dev \
              libpulse-dev \
              libudev-dev \
              libxi-dev \
              libxrandr-dev \
              libwayland-dev

    .. tab:: Fedora

        ::

            sudo dnf install -y \
              scons \
              pkgconfig \
              gcc-c++ \
              libstdc++-static \
              wayland-devel

    .. tab:: FreeBSD

        ::

            pkg install -y \
              devel/scons \
              pkgconf \
              xorg-libraries \
              libXcursor \
              libXrandr \
              libXi \
              xorgproto \
              libGLU \
              alsa-lib \
              pulseaudio \
              wayland

    .. tab:: Gentoo

        ::

            emerge --sync
            emerge -an \
              dev-build/scons \
              x11-libs/libX11 \
              x11-libs/libXcursor \
              x11-libs/libXinerama \
              x11-libs/libXi \
              dev-util/wayland-scanner \
              media-libs/mesa \
              media-libs/glu \
              media-libs/alsa-lib \
              media-sound/pulseaudio

    .. tab:: Mageia

        ::

            sudo urpmi --auto \
              scons \
              task-c++-devel \
              wayland-devel \
              "pkgconfig(alsa)" \
              "pkgconfig(glu)" \
              "pkgconfig(libpulse)" \
              "pkgconfig(udev)" \
              "pkgconfig(x11)" \
              "pkgconfig(xcursor)" \
              "pkgconfig(xinerama)" \
              "pkgconfig(xi)" \
              "pkgconfig(xrandr)"

    .. tab:: NetBSD

        ::

            pkg_add pkgin
            pkgin -y install \
              pkg-config \
              py313-scons \
              wayland \
              pulseaudio

    .. tab:: OpenBSD

        ::

            pkg_add -I \
              scons \
              wayland \
              pulseaudio

    .. tab:: openKylin

        ::

            sudo apt update
            sudo apt install -y \
              python3-pip \
              build-essential \
              pkg-config \
              libx11-dev \
              libxcursor-dev \
              libxinerama-dev \
              libgl1-mesa-dev \
              libglu1-mesa-dev \
              libasound2-dev \
              libpulse-dev \
              libudev-dev \
              libxi-dev \
              libxrandr-dev \
              libwayland-dev
            sudo pip install scons

    .. tab:: openSUSE

        ::

            sudo zypper install -y \
              scons \
              pkgconfig \
              libX11-devel \
              libXcursor-devel \
              libXrandr-devel \
              libXinerama-devel \
              libXi-devel \
              wayland-devel \
              Mesa-libGL-devel \
              alsa-devel \
              libpulse-devel \
              libudev-devel \
              gcc-c++ \
              libGLU1

    .. tab:: Solus

        ::

            eopkg install -y \
              -c system.devel \
              scons \
              libxcursor-devel \
              libxinerama-devel \
              libxi-devel \
              libxrandr-devel \
              wayland-devel \
              mesalib-devel \
              libglu \
              alsa-lib-devel \
              pulseaudio-devel

ការចងក្រង
---------

បើក terminal រួចចូលទៅកាន់ថតឫស (root dir) នៃកូដប្រភពម៉ាស៊ីន (engine) ហើយវាយ៖

::

    scons platform=linuxbsd

.. note::

    មុនកំណែ Godot 4.0 គោលដៅ Linux/\*BSD ត្រូវបានហៅថា ``x11`` ជំនួសឱ្យ
    ``linuxbsd``។ ប្រសិនបើអ្នកកំពុងចង់ចងក្រង Godot 3.x សូមប្រាកដថាប្រើ
    `សាខា 3.x នៃឯកសារនេះ <https://docs.godotengine.org/en/3.6/development/compiling/compiling_for_x11.html>`__។

.. tip::
    ប្រសិនបើអ្នកកំពុងចងក្រង Godot ដើម្បីធ្វើការកែប្រែ ឬរួមចំណែកដល់ម៉ាស៊ីន
    អ្នកប្រហែលជាចង់ប្រើជម្រើស SCons ``dev_build=yes`` ឬ ``dev_mode=yes``។
    សូមមើល :ref:`doc_introduction_to_the_buildsystem_development_and_production_aliases`
    សម្រាប់ព័ត៌មានបន្ថែម។

ប្រសិនបើអ្វីៗដំណើរការទៅដោយរលូន ឯកសារប្រតិបត្តិគោលលទ្ធផលនឹងត្រូវបានដាក់នៅក្នុង
ថតរង "bin"។ ឯកសារប្រតិបត្តិនេះមានម៉ាស៊ីនទាំងមូល ហើយ
ដំណើរការដោយគ្មានភាពអាស្រ័យ (dependencies) អ្វីឡើយ។ ការដំណើរការវានឹងបើក Project
Manager។

.. note::

    ប្រសិនបើអ្នកចង់ចងក្រងដោយប្រើ Clang ជំនួសឱ្យ GCC សូមប្រើពាក្យបញ្ជានេះ៖

    ::

        scons platform=linuxbsd use_llvm=yes

    ការប្រើប្រាស់ Clang ហាក់ដូចជាតម្រូវការសម្រាប់ OpenBSD បើមិនដូច្នោះទេពុម្ពអក្សរ (fonts)
    នឹងមិនត្រូវបានបង្កើតឡើយ។
    សម្រាប់ឧបករណ៍ស្ថាបត្យកម្ម RISC-V សូមប្រើ compiler Clang ជំនួសឱ្យ compiler GCC។

.. note::

    ការចងក្រងនៅលើវេទិកាមួយចំនួនដូចជា OpenBSD អាចត្រូវការអង្គចងចាំ (memory) ច្រើនជាង
    ចំនួនដែលមានតាមលំនាំដើម។
    ដើម្បីបង្កើនដែនកំណត់អង្គចងចាំនៅលើ OpenBSD ក្នុងកម្រិតអតិបរមាសម្រាប់អ្នកប្រើប្រាស់បច្ចុប្បន្ន
    សូមដំណើរការ ``ulimit -d {new amount in kB}``។

.. tip:: ប្រសិនបើអ្នកកំពុងចងក្រង Godot សម្រាប់ការប្រើប្រាស់ជាក់ស្ដែង (production) អ្នកអាច
         ធ្វើឱ្យឯកសារប្រតិបត្តិចុងក្រោយមានទំហំតូចជាង និងលឿនជាងមុន ដោយបន្ថែម
         ជម្រើស SCons ``production=yes``។ វាបើកដំណើរការការបង្កើនប្រសិទ្ធភាព compiler
         បន្ថែម និង link-time optimization (LTO)។

         LTO ត្រូវការពេលខ្លះដើម្បីដំណើរការ ហើយត្រូវការ RAM ទំនេរប្រហែល 7 GB
         អំឡុងពេលចងក្រង។ ប្រសិនបើអ្នកអស់អង្គចងចាំជាមួយជម្រើសខាងលើ
         សូមប្រើ ``production=yes lto=none`` ឬ ``production=yes lto=thin`` សម្រាប់
         ទម្រង់ LTO ដែលស្រាលជាងប៉ុន្តែមានប្រសិទ្ធភាពតិចជាង។

.. note:: ប្រសិនបើអ្នកចង់ប្រើការកំណត់កម្មវិធីកែសម្រួលដាច់ដោយឡែកសម្រាប់ Godot builds ផ្ទាល់ខ្លួនរបស់អ្នក
          និងការចេញផ្សាយផ្លូវការ អ្នកអាចបើក
          :ref:`doc_data_paths_self_contained_mode` ដោយបង្កើតឯកសារឈ្មោះ
          ``._sc_`` ឬ ``_sc_`` នៅក្នុងថត ``bin/``។

ការចងក្រងជាមួយការគាំទ្រ AccessKit
----------------------------------

AccessKit ផ្តល់ការគាំទ្រសម្រាប់កម្មវិធីអានអេក្រង់ (screen readers)។

តាមលំនាំដើម Godot ត្រូវបានបង្កើតជាមួយ AccessKit ដែលភ្ជាប់ជាលក្ខណៈថាមវន្ត (dynamically linked)។
អ្នកអាចប្រើវាដោយដាក់ ``accesskit.so`` នៅជាប់នឹងឯកសារប្រតិបត្តិ។

.. note:: អ្នកក៏អាចប្រើ AccessKit ដែលភ្ជាប់ជាលក្ខណៈថាមវន្តជាមួយគំរូនាំចេញផងដែរ ដោយប្តូរឈ្មោះ
          SO ទៅជា ``accesskit.{architecture}.so``
          ហើយដាក់វានៅជាប់នឹងឯកសារប្រតិបត្តិគំរូនាំចេញ នោះបណ្ណាល័យទាំងនោះនឹង
          ត្រូវបានចម្លងដោយស្វ័យប្រវត្តិអំឡុងពេលដំណើរការនាំចេញ។

ដើម្បីចងក្រង Godot ជាមួយ AccessKit ដែលភ្ជាប់ជាលក្ខណៈឋិតិវន្ត (statically linked)៖

- ទាញយកបណ្ណាល័យឋិតិវន្តដែលបានបង្កើតរួចជាស្រេចពី `បណ្ណាល័យ godot-accesskit-c-static <https://github.com/godotengine/godot-accesskit-c-static/releases>`_ រួចពន្លាវា។
- នៅពេលបង្កើត Godot សូមបន្ថែម ``accesskit_sdk_path={path}`` ដើម្បីប្រាប់ SCons ពីកន្លែងដែលត្រូវរកបណ្ណាល័យ AccessKit៖

    ::

        scons platform=linuxbsd accesskit_sdk_path=<...>

.. note:: ជាជម្រើស អ្នកអាចបង្កើតបណ្ណាល័យ godot-angle-static ដោយខ្លួនឯងតាម
          ជំហានខាងក្រោម៖

          1. Clone ថត `godot-accesskit-c-static <https://github.com/godotengine/godot-accesskit-c-static/>`_
             រួចចូលទៅកាន់ថតនោះ។
          2. ដំណើរការពាក្យបញ្ជាខាងក្រោម៖

          ::

              cd accesskit-c
              cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
              cmake --build build
              cmake --install build

          បណ្ណាល័យឋិតិវន្ត AccessKit គួរតែត្រូវបានបង្កើតដោយប្រើ compiler ដូចគ្នាដែលអ្នកកំពុង
          ប្រើសម្រាប់បង្កើត Godot។

ការដំណើរការ headless/server build
----------------------------------

ដើម្បីដំណើរការក្នុងរបៀប *headless* ដែលផ្តល់មុខងារកម្មវិធីកែសម្រួលសម្រាប់នាំចេញ
គម្រោងដោយស្វ័យប្រវត្តិ សូមប្រើ build ធម្មតា៖

::

    scons platform=linuxbsd target=editor

ហើយបន្ទាប់មកប្រើអាគុយម៉ង់បន្ទាត់ពាក្យបញ្ជា ``--headless``៖

::

    ./bin/godot.linuxbsd.editor.x86_64 --headless

ដើម្បីចងក្រង debug *server* build ដែលអាចប្រើជាមួយ
:ref:`ឧបករណ៍បំបាត់កំហុសពីចម្ងាយ <doc_command_line_tutorial>` សូមប្រើ៖

::

    scons platform=linuxbsd target=template_debug

ដើម្បីចងក្រង *server* build ដែលត្រូវបានបង្កើនប្រសិទ្ធភាពដើម្បីដំណើរការម៉ាស៊ីនមេហ្គេមដាច់ដោយឡែក សូមប្រើ៖

::

    scons platform=linuxbsd target=template_release production=yes

ការបង្កើតគំរូនាំចេញ
-------------------

.. warning:: ជាធម្មតា ឯកសារគោល Linux នឹងមិនដំណើរការលើ distributions ដែល
             ចាស់ជាង distribution ដែលពួកវាត្រូវបានបង្កើតឡើងនោះទេ។ ប្រសិនបើអ្នកចង់
             ចែកចាយឯកសារគោលដែលដំណើរការលើ distributions ភាគច្រើន
             អ្នកគួរបង្កើតវានៅលើ distribution ចាស់មួយដូចជា Ubuntu 20.04។
             អ្នកអាចប្រើម៉ាស៊ីននិម្មិត (virtual machine) ឬ container ដើម្បីរៀបចំ
             បរិស្ថានបង្កើតដែលសមស្រប។


ដើម្បីបង្កើតគំរូនាំចេញ Linux ឬ \*BSD សូមដំណើរការប្រព័ន្ធបង្កើតជាមួយនឹង
ប៉ារ៉ាម៉ែត្រដូចខាងក្រោម៖

-  (32 bits)

::

    scons platform=linuxbsd target=template_release arch=x86_32
    scons platform=linuxbsd target=template_debug arch=x86_32

-  (64 bits)

::

    scons platform=linuxbsd target=template_release arch=x86_64
    scons platform=linuxbsd target=template_debug arch=x86_64

ចំណាំថា ការចងក្រងឆ្លងវេទិកាសម្រាប់ចំនួន bit ផ្ទុយគ្នា (64/32) ពីវេទិកាម៉ាស៊ីនរបស់អ្នក
មិនតែងតែត្រង់ទៅត្រង់មកទេ ហើយអាចត្រូវការបរិស្ថាន chroot។

ដើម្បីបង្កើតគំរូនាំចេញស្តង់ដារ ឯកសារលទ្ធផលនៅក្នុងថត ``bin/``
ត្រូវតែចម្លងទៅកាន់៖

::

    $HOME/.local/share/godot/export_templates/<version>/

ហើយដាក់ឈ្មោះដូចនេះ (សូម្បីតែសម្រាប់ \*BSD ដែលត្រូវបាន Godot មើលឃើញថាជា "Linux/X11")៖

.. code:: text

    linux_debug.arm32
    linux_debug.arm64
    linux_debug.x86_32
    linux_debug.x86_64
    linux_release.arm32
    linux_release.arm64
    linux_release.x86_32
    linux_release.x86_64

ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកកំពុងសរសេរម៉ូឌុលផ្ទាល់ខ្លួន ឬកូដ C++ ផ្ទាល់ខ្លួន អ្នកអាច
កំណត់រចនាសម្ព័ន្ធឯកសារគោលរបស់អ្នកជាគំរូនាំចេញផ្ទាល់ខ្លួន
នៅក្នុងម៉ឺនុយនាំចេញគម្រោងជំនួសវិញ។ អ្នកត្រូវតែបើក **Advanced Options**
ដើម្បីកំណត់វា។

.. image:: img/lintemplates.webp

អ្នកមិនចាំបាច់ចម្លងវាទេ អ្នកគ្រាន់តែអាចយោងទៅកាន់ឯកសារលទ្ធផល
នៅក្នុងថត ``bin/`` នៃថតប្រភព Godot របស់អ្នក ដូច្នេះនៅពេលអ្នកបង្កើត
លើកក្រោយ អ្នកនឹងមានគំរូផ្ទាល់ខ្លួនដែលបានយោងរួចជាស្រេចដោយស្វ័យប្រវត្តិ។

ការចងក្រងឆ្លងវេទិកាសម្រាប់ឧបករណ៍ RISC-V
----------------------------------------

ដើម្បីចងក្រងឆ្លងវេទិកា Godot សម្រាប់ឧបករណ៍ RISC-V យើងត្រូវរៀបចំធាតុដូចខាងក្រោម៖

- `riscv-gnu-toolchain <https://github.com/riscv-collab/riscv-gnu-toolchain/releases>`__។
  ទោះបីជាយើងនឹងមិនប្រើវាដោយផ្ទាល់ក៏ដោយ វាផ្តល់ឱ្យយើងនូវ sysroot ក៏ដូចជា
  ឯកសារ header និងបណ្ណាល័យដែលយើងនឹងត្រូវការ។ មានកំណែជាច្រើនសម្រាប់ជ្រើសរើស
  ប៉ុន្តែ toolchain កាន់តែចាស់ ឯកសារគោលចុងក្រោយរបស់យើងកាន់តែឆបគ្នា។
  ប្រសិនបើមិនប្រាកដ សូម `ប្រើកំណែនេះ <https://github.com/riscv-collab/riscv-gnu-toolchain/releases/tag/2023.07.07>`__
  ហើយទាញយក ``riscv64-glibc-ubuntu-20.04-gcc-nightly-2023.07.07-nightly.tar.gz``។ ពន្លា
  វានៅកន្លែងណាមួយហើយចងចាំផ្លូវរបស់វា។
- `mold <https://github.com/rui314/mold/releases>`__។ linker ដ៏លឿននេះ
  គឺជាកម្មវិធីតែមួយគត់ដែលភ្ជាប់ឯកសារគោលលទ្ធផលបានត្រឹមត្រូវ។ ទាញយកវា ពន្លាវា
  ហើយត្រូវប្រាកដថាបន្ថែមថត ``bin`` របស់វាទៅក្នុង PATH របស់អ្នក។ ដំណើរការ
  ``mold --help | grep support`` ដើម្បីពិនិត្យមើលថាតើកំណែ Mold របស់អ្នកគាំទ្រ RISC-V ឬអត់។
  ប្រសិនបើអ្នកមិនឃើញ RISC-V ទេ Mold របស់អ្នកប្រហែលជាត្រូវអាប់ដេត។

ដើម្បីធ្វើឱ្យការយោង toolchain របស់យើងកាន់តែងាយស្រួល យើងអាចកំណត់អថេរ
បរិស្ថានដូចនេះ៖

::

    export RISCV_TOOLCHAIN_PATH="path to toolchain here"

វិធីនេះ យើងនឹងមិនចាំបាច់កំណត់ទីតាំងថតដោយដៃ
រាល់ពេលដែលយើងចង់យោងវាឡើយ។

ជាមួយនឹងការរៀបចំខាងលើទាំងអស់ ឥឡូវនេះយើងត្រៀមខ្លួនរួចរាល់ដើម្បីបង្កើត Godot ហើយ។

ចូលទៅកាន់ថតឫសនៃកូដប្រភព ហើយប្រតិបត្តិពាក្យបញ្ជា build ខាងក្រោម៖

::

    PATH="$RISCV_TOOLCHAIN_PATH/bin:$PATH" \
    scons arch=rv64 use_llvm=yes linker=mold lto=none target=editor \
        ccflags="--sysroot=$RISCV_TOOLCHAIN_PATH/sysroot --gcc-toolchain=$RISCV_TOOLCHAIN_PATH -target riscv64-unknown-linux-gnu" \
        linkflags="--sysroot=$RISCV_TOOLCHAIN_PATH/sysroot --gcc-toolchain=$RISCV_TOOLCHAIN_PATH -target riscv64-unknown-linux-gnu"

.. note::

    RISC-V GCC មាន `កំហុសជាមួយប្រតិបត្តិការ atomic របស់វា <https://github.com/riscv-collab/riscv-gcc/issues/15>`__
    ដែលរារាំងវាពីការចងក្រង Godot ឱ្យបានត្រឹមត្រូវ។ នោះហើយជាមូលហេតុដែល Clang ត្រូវបានប្រើជំនួសវិញ។ ត្រូវប្រាកដថា
    វា *អាច* ចងក្រងទៅជា RISC-V បាន។ អ្នកអាចផ្ទៀងផ្ទាត់ដោយប្រតិបត្តិពាក្យបញ្ជានេះ ``clang -print-targets``
    ហើយត្រូវប្រាកដថាអ្នកឃើញ ``riscv64`` នៅក្នុងបញ្ជីគោលដៅ។

.. warning:: កូដខាងលើរួមបញ្ចូលការបន្ថែម ``$RISCV_TOOLCHAIN_PATH/bin`` ទៅក្នុង PATH
             ប៉ុន្តែសម្រាប់តែពាក្យបញ្ជា ``scons`` ខាងក្រោមប៉ុណ្ណោះ។ ដោយសារ riscv-gnu-toolchain ប្រើ
             Clang ផ្ទាល់ខ្លួនរបស់វាដែលមានទីតាំងនៅក្នុងថត ``bin`` ការបន្ថែម ``$RISCV_TOOLCHAIN_PATH/bin``
             ទៅក្នុងអថេរបរិស្ថាន PATH របស់អ្នកប្រើប្រាស់របស់អ្នក អាចរារាំងអ្នកពីការចូលប្រើ
             កំណែ Clang ផ្សេងទៀត ប្រសិនបើមានមួយត្រូវបានដំឡើង។ ដោយហេតុផលនេះ វាមិនត្រូវបានណែនាំឱ្យ
             បន្ថែមថត bin ជាអចិន្ត្រៃយ៍ឡើយ។ អ្នកក៏អាចលុបបន្ទាត់ ``PATH="$RISCV_TOOLCHAIN_PATH/bin:$PATH"`` ចោលផងដែរ
             ប្រសិនបើអ្នកចង់ប្រើ scons ជាមួយកំណែ Clang ដែលបានដំឡើងដោយខ្លួនឯង ប៉ុន្តែវាអាចមាន
             បញ្ហាភាពឆបគ្នាជាមួយ riscv-gnu-toolchain។

ពាក្យបញ្ជានេះមានលក្ខណៈស្រដៀងគ្នា ប៉ុន្តែមានការផ្លាស់ប្តូរសំខាន់ៗមួយចំនួន។ ``ccflags`` និង
``linkflags`` បន្ថែម flags បន្ថែមទៅក្នុង build។ ``--sysroot`` ចង្អុលទៅ
ថតដែលក្លែងធ្វើប្រព័ន្ធ Linux ដែលមាន headers, បណ្ណាល័យ
និងឯកសារ ``.so`` ទាំងអស់ដែល Clang នឹងប្រើ។ ``--gcc-toolchain`` ប្រាប់ Clang ពីកន្លែងដែល
toolchain ពេញលេញស្ថិតនៅ ហើយ ``-target riscv64-unknown-linux-gnu``
បង្ហាញប្រាប់ Clang ពីស្ថាបត្យកម្មគោលដៅ និង OS ដែលយើងចង់បង្កើតសម្រាប់។

ប្រសិនបើអ្វីៗដំណើរការទៅដោយរលូន ឥឡូវនេះអ្នកគួរតែឃើញថត ``bin`` ហើយនៅក្នុងនោះ
មានឯកសារគោលស្រដៀងនឹងខាងក្រោម៖

.. code:: text

    godot.linuxbsd.editor.rv64.llvm

ឥឡូវនេះអ្នកអាចចម្លងឯកសារប្រតិបត្តិនេះទៅកាន់ឧបករណ៍ RISC-V ដែលអ្នកចូលចិត្ត
បន្ទាប់មកបើកដំណើរការវានៅទីនោះដោយចុចពីរដង ដែលគួរតែបើក
កម្មវិធីគ្រប់គ្រងគម្រោង (project manager)។

ប្រសិនបើក្រោយមកអ្នកសម្រេចចិត្តចងក្រងគំរូនាំចេញ សូមចម្លងពាក្យបញ្ជា build
ខាងលើ ប៉ុន្តែប្តូរតម្លៃនៃ ``target`` ទៅជា ``template_debug`` សម្រាប់
debug build ឬ ``template_release`` សម្រាប់ release build។

ការប្រើប្រាស់ Clang និង LLD សម្រាប់ការអភិវឌ្ឍកាន់តែលឿន
-------------------------------------------------------

អ្នកក៏អាចប្រើ Clang និង LLD ដើម្បីបង្កើត Godot ផងដែរ។ វាមានគុណសម្បត្តិពីរយ៉ាងបើប្រៀបធៀបទៅនឹង
ការរៀបចំ GCC + GNU ld លំនាំដើម៖

- LLD ភ្ជាប់ Godot លឿនជាងគួរឱ្យកត់សម្គាល់បើប្រៀបធៀបទៅនឹង GNU ld ឬ gold។ វានាំឱ្យ
  ពេលវេលាធ្វើតេស្តឡើងវិញ (iteration times) កាន់តែលឿន។
- Clang មានទំនោរផ្តល់សារកំហុសដែលមានប្រយោជន៍ជាងបើប្រៀបធៀបទៅនឹង GCC។

ដើម្បីធ្វើដូច្នេះ សូមដំឡើង Clang និងកញ្ចប់ ``lld`` ពីកម្មវិធីគ្រប់គ្រងកញ្ចប់នៃ distribution របស់អ្នក
បន្ទាប់មកប្រើពាក្យបញ្ជា SCons ខាងក្រោម៖

::

    scons platform=linuxbsd use_llvm=yes linker=lld

បន្ទាប់ពីការ build បានបញ្ចប់ ឯកសារគោលថ្មីដែលមានកន្ទុយ ``.llvm`` នឹងត្រូវបាន
បង្កើតនៅក្នុងថត ``bin/``។

វានៅតែត្រូវបានណែនាំឱ្យប្រើ GCC សម្រាប់ production builds ព្រោះវាជា compiler ដែលប្រើ
សម្រាប់ build ផ្លូវការ ហើយត្រូវបានសាកល្បងយ៉ាងម៉ត់ចត់ជាង។

ប្រសិនបើកំហុសនេះកើតឡើង៖

.. code:: text

    /usr/bin/ld: cannot find -l:libatomic.a: No such file or directory

មានដំណោះស្រាយពីរ៖

- នៅក្នុងពាក្យបញ្ជា SCons របស់អ្នក សូមបន្ថែមប៉ារ៉ាម៉ែត្រ ``use_static_cpp=no``។
- អនុវត្តតាម `ការណែនាំទាំងនេះ <https://github.com/ivmai/libatomic_ops#installation-and-usage>`__ ដើម្បីកំណត់រចនាសម្ព័ន្ធ បង្កើត និង
  ដំឡើង ``libatomic_ops``។ បន្ទាប់មក ចម្លង ``/usr/lib/libatomic_ops.a`` ទៅ ``/usr/lib/libatomic.a`` ឬបង្កើត soft link
  ទៅ ``libatomic_ops`` ដោយពាក្យបញ្ជា ``ln -s /usr/lib/libatomic_ops.a /usr/lib/libatomic.a``។ soft link អាចធានាថា
  ``libatomic_ops`` ចុងក្រោយបំផុតនឹងត្រូវបានប្រើដោយមិនចាំបាច់ចម្លងវារាល់ពេលដែលវាត្រូវបានអាប់ដេតឡើយ។

ការប្រើប្រាស់ mold សម្រាប់ការអភិវឌ្ឍកាន់តែលឿន
-----------------------------------------------

សម្រាប់ការភ្ជាប់ (linking) ដែលលឿនជាង LLD ទៅទៀត អ្នកអាចប្រើ `mold <https://github.com/rui314/mold>`__។
mold អាចត្រូវបានប្រើជាមួយទាំង GCC ឬ Clang។

.. tabs::
    .. tab:: Debian/Ubuntu

        ::

            sudo apt-get update
            sudo apt-get install -y mold

    .. tab:: Fedora

        ::

            sudo dnf install -y mold

    .. tab:: Arch Linux

        ::

            pacman -Sy --noconfirm --needed mold

នៅពេលដែល mold ត្រូវបានដំឡើង សូមប្រើពាក្យបញ្ជា SCons ខាងក្រោមនៅពេលចងក្រង Godot៖

  ::

    scons platform=linuxbsd linker=mold

ការប្រើប្រាស់បណ្ណាល័យប្រព័ន្ធសម្រាប់ការអភិវឌ្ឍកាន់តែលឿន
-----------------------------------------------------------

`Godot រួមបញ្ចូលកូដប្រភពនៃបណ្ណាល័យភាគីទីបីផ្សេងៗ។ <https://github.com/godotengine/godot/tree/master/thirdparty>`__
អ្នកអាចជ្រើសរើសប្រើកំណែប្រព័ន្ធ (system versions) នៃបណ្ណាល័យភាគីទីបីជំនួសវិញ។
វិធីនេះធ្វើឱ្យឯកសារគោល Godot ភ្ជាប់បានលឿនជាងមុន ដោយសារបណ្ណាល័យភាគីទីបីត្រូវបាន
ភ្ជាប់ជាលក្ខណៈថាមវន្ត (dynamically linked)។ ដូច្នេះ ពួកវាមិនចាំបាច់ភ្ជាប់ជាលក្ខណៈឋិតិវន្ត
រាល់ពេលដែលអ្នកបង្កើតម៉ាស៊ីននោះទេ (សូម្បីតែលើការផ្លាស់ប្តូរបន្តិចបន្តួចក៏ដោយ)។

ទោះជាយ៉ាងណាក៏ដោយ មិនមែនគ្រប់ Linux distributions ទាំងអស់សុទ្ធតែមានកញ្ចប់សម្រាប់បណ្ណាល័យភាគីទីបី
នោះទេ (ឬពួកវាអាចមិនទាន់សម័យ)។

ការប្តូរទៅប្រើបណ្ណាល័យប្រព័ន្ធអាចកាត់បន្ថយពេលវេលាភ្ជាប់បានច្រើនវិនាទីនៅលើ CPU យឺតៗ
ប៉ុន្តែវាត្រូវការការសាកល្បងដោយដៃអាស្រ័យលើ Linux distribution របស់អ្នក។ ម្យ៉ាងទៀត
អ្នកអាចមិនអាចប្រើបណ្ណាល័យប្រព័ន្ធសម្រាប់អ្វីៗគ្រប់យ៉ាងបានទេ ដោយសារកំហុសនៅក្នុង
កញ្ចប់បណ្ណាល័យប្រព័ន្ធ (ឬនៅក្នុងប្រព័ន្ធបង្កើត ព្រោះមុខងារនេះត្រូវបាន
សាកល្បងតិចតួចជាង)។

ដើម្បីចងក្រង Godot ជាមួយបណ្ណាល័យប្រព័ន្ធ សូមដំឡើងភាពអាស្រ័យទាំងនេះ **បន្ថែមពីលើ** ភាពអាស្រ័យដែលមាន
រាយក្នុង :ref:`doc_compiling_for_linuxbsd_oneliners`៖

.. tabs::

    .. tab:: Debian/Ubuntu

        ::

            sudo apt-get update
            sudo apt-get install -y \
              libembree-dev \
              libenet-dev \
              libfreetype-dev \
              libpng-dev \
              zlib1g-dev \
              libgraphite2-dev \
              libharfbuzz-dev \
              libogg-dev \
              libtheora-dev \
              libvorbis-dev \
              libwebp-dev \
              libmbedtls-dev \
              libminiupnpc-dev \
              libpcre2-dev \
              libsdl3-dev \
              libzstd-dev \
              libsquish-dev \
              libicu-dev

    .. tab:: Fedora

        ::

            sudo dnf install -y \
              embree-devel \
              enet-devel \
              glslang-devel \
              graphite2-devel \
              harfbuzz-devel \
              libicu-devel \
              libsquish-devel \
              libtheora-devel \
              libvorbis-devel \
              libwebp-devel \
              libzstd-devel \
              mbedtls-devel \
              miniupnpc-devel \
              SDL3-devel

បន្ទាប់ពីដំឡើងកញ្ចប់ដែលត្រូវការទាំងអស់រួច សូមប្រើពាក្យបញ្ជាខាងក្រោមដើម្បីបង្កើត Godot៖

.. NOTE: Some `builtin_` options aren't used here because they break the build as of January 2023
   (tested on Fedora 37).

::

    scons platform=linuxbsd builtin_embree=no builtin_enet=no builtin_freetype=no builtin_graphite=no builtin_harfbuzz=no builtin_libogg=no builtin_libpng=no builtin_libtheora=no builtin_libvorbis=no builtin_libwebp=no builtin_mbedtls=no builtin_miniupnpc=no builtin_pcre2=no builtin_sdl=no builtin_zlib=no builtin_zstd=no

នៅលើ Debian stable អ្នកនឹងត្រូវដក ``builtin_embree=no`` ចេញ ដោយសារកំណែ Embree
ដែលផ្តល់ដោយប្រព័ន្ធចាស់ពេកមិនអាចដំណើរការជាមួយសាខា ``master`` ចុងក្រោយរបស់ Godot បានទេ
(ដែលតម្រូវឱ្យមាន Embree 4)។

អ្នកអាចមើលបញ្ជីនៃបណ្ណាល័យភ្ជាប់មកជាមួយ (built-in) ទាំងអស់ដែលមានជម្រើសប្រព័ន្ធជំនួសដោយ
ដំណើរការ ``scons -h`` បន្ទាប់មករកមើលជម្រើសដែលផ្តើមដោយ ``builtin_``។

.. warning::

    នៅពេលប្រើបណ្ណាល័យប្រព័ន្ធ ឯកសារគោលលទ្ធផលនឹង **មិន** អាចយកទៅប្រើឆ្លង
    Linux distributions ផ្សេងទៀតបានទៀតទេ។ កុំប្រើវិធីសាស្ត្រនេះសម្រាប់បង្កើត
    ឯកសារគោលដែលអ្នកមានបំណងចែកចាយដល់អ្នកដទៃ លុះត្រាតែអ្នកកំពុងបង្កើត
    កញ្ចប់សម្រាប់ Linux distribution មួយ។
