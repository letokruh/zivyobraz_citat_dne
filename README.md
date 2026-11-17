# zivyobraz_citat_dne

Bible verse of the day from [vira.cz](https://www.vira.cz/biblicky-citat.php)
pushed to zivyObraz as `bible_verse` and `bible_ref`.

Python standard library only. Runs on the Raspberry Pi from a systemd user timer
at 05:00 (`~/.config/systemd/user/citat-dne.{service,timer}`); Docker is gone.

    python3 citat_dne.py      # needs ZIVYOBRAZ_API_IMPORT_KEY in .env here
    systemctl --user list-timers citat-dne.timer
