gcc -O3 -march=native -ffast-math -fopenmp film/creature.c -o creature -lm 2>&1 | grep -E "error"
./creature head closed head.bin; ./creature body loom loom.bin; ./creature body stand body.bin; ./creature man phone man.bin; ./creature man down man_down.bin; ./creature hum calm hum_calm.bin; ./creature hum shock hum_shock.bin; ./creature man swing man_swing.bin
