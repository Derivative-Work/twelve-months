#!/usr/bin/env bash
# The v1.0 release (human interventions 65; production log 84; decisions 41), after Chapter One's scripts/release.sh
# (same author, MIT): the upload files with their captions and thumbnail, and the production archive git doesn't hold,
# in tars under GitHub's 2 GiB per-asset limit. Staged in release/ (git-ignored; the videos hard-linked), then a draft
# GitHub release of this repository with docs/release_notes.md, for the human to publish.
#
#   twelve-months_1440p.mp4          the main video, the YouTube upload file (renders/final/, candidate 7)
#   twelve-months_short_<id>.mp4     the five Shorts, 1080x1920 (renders/shorts/), in METADATA.md's order. Their sung
#                                    lines are in the picture; they have no caption files
#   twelve-months.en.srt             the main video's captions (subtitles/)
#   twelve-months_thumbnail.jpg      the thumbnail for the upload (1280x720), and twelve-months_thumbnail.png, the same
#                                    picture lossless
#   inputs-suno.tar   Suno's audio, which can't be regenerated: the take as downloaded (audio/song) and its twelve
#                     Suno Studio stems (audio/stems/suno)
#   inputs-mix.tar    the video's soundtrack (renders/rough/release_1440p/audio.wav) and what it is made from: the
#                     creator's audio cut and its stems (audio/cut), the cut post-filtered (audio/postfilter), the
#                     wind and the carillon made in code (audio/fx, without the bells' test and preview)
#   takes-<n>.tar     every generated still, clip, lip-sync take, face and prop pass, sheet, reference and mask
#                     (assets/gen), used or not, in name order, split into tars of at most 1.9 GB
#   SHA256SUMS        for every file above; the files inside the tars are in MANIFEST.sha256
# Left out (decisions 41): the SeedVR2 upscales the cut is built on (assets/gen/upscaled, 49 GB) and the upscaler's
# tests (assets/gen/upscale_test), which the logged commands make again from the takes; the still of the creator's
# own hand cut from their snap footage (assets/gen/snap_plate), and all of that footage (assets/human); the derived
# stems that drive the lip sync (audio/stems/derived), the audio tests (audio/test), the frames and layers of every
# render (renders/), the earlier candidates and every reject (archive/), which regenerate from the logged commands and
# are listed in MANIFEST.sha256; and the Claude Code session transcript.
#
# Usage: scripts/release.sh [--create]   (stages release/; --create also makes the draft release v1.0 with gh and
#                                          uploads the files, skipping any already there at the same size, so a
#                                          stopped upload resumes with the same command)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
TAG=v1.0
RC=rc7
R=release
P=twelve-months
SHORTS=(storm deadline available five_hundreds doesnt_count)  # METADATA.md's order
MAXTAR=1900000000
mkdir -p "$R"
rm -f "$R"/*.mp4 "$R"/*.srt "$R"/*.png "$R"/*.jpg "$R"/*.tar "$R"/*.list "$R"/SHA256SUMS
FILES=("${P}_1440p.mp4")
ln "renders/final/${P}_1440p_$RC.mp4" "$R/${P}_1440p.mp4"
for s in "${SHORTS[@]}"; do
  ln "renders/shorts/$s.mp4" "$R/${P}_short_$s.mp4"
  FILES+=("${P}_short_$s.mp4")
done
cp "subtitles/$P.en.srt" "$R/$P.en.srt"
cp renders/final/thumbnail_door.jpg "$R/${P}_thumbnail.jpg"
cp renders/final/thumbnail_door.png "$R/${P}_thumbnail.png"
FILES+=("$P.en.srt" "${P}_thumbnail.jpg" "${P}_thumbnail.png")
# Sorted, without the local user and group, so the same files give the same tar.
TAR=(tar --sort=name --owner=0 --group=0 --numeric-owner)
"${TAR[@]}" -cf "$R/inputs-suno.tar" audio/song/$P-suno.wav audio/stems/suno
"${TAR[@]}" --exclude=audio/fx/bells/test --exclude=audio/fx/bells/preview_end_cards.wav -cf "$R/inputs-mix.tar" \
  renders/rough/release_1440p/audio.wav audio/cut audio/postfilter audio/fx
FILES+=(inputs-suno.tar inputs-mix.tar)
# The takes: every file under assets/gen but the upscales and the hand, in name order, cut into tars by size.
find assets/gen -path assets/gen/upscaled -prune -o -path assets/gen/upscale_test -prune -o \
  -path assets/gen/snap_plate -prune -o -type f -printf '%s\t%p\n' | LC_ALL=C sort -t $'\t' -k2,2 |
  awk -F'\t' -v max=$MAXTAR -v dir="$R" '{ if (n == 0 || sum + $1 > max) { n++; sum = 0 } sum += $1;
    print $2 > (dir "/takes-" n ".list") }'
for list in $(ls "$R"/takes-*.list | sort -V); do
  t="$(basename "$list" .list).tar"
  "${TAR[@]}" --no-recursion -cf "$R/$t" -T "$list"
  FILES+=("$t")
done
rm -f "$R"/takes-*.list
(cd "$R" && sha256sum "${FILES[@]}" > SHA256SUMS)
for f in "${FILES[@]}" SHA256SUMS; do
  (( $(stat -c %s "$R/$f") < 2147483648 )) || { echo "$f is over 2 GiB" >&2; exit 1; }
done
# nothing of the creator's footage, and every file in the tars as the manifest lists it
for f in "${FILES[@]}"; do
  [[ $f == *.tar ]] || continue
  tar -tf "$R/$f" | grep -q -e 'assets/human' -e 'snap_plate' -e 'assets/gen/upscale' && {
    echo "$f holds the creator's footage or the upscales" >&2; exit 1; }
  tar -tf "$R/$f" | grep -v '/$' | while IFS= read -r g; do
    grep -qF "  $g" MANIFEST.sha256 || { echo "$g: not in MANIFEST.sha256" >&2; exit 1; }
  done
  echo "$f: $(tar -tf "$R/$f" | grep -vc '/$') files"
done
# and the manifest still matching the files in the tars, the videos and the thumbnail
(grep -F -e "  audio/song/" -e "  audio/stems/suno/" -e "  audio/cut/" -e "  audio/postfilter/" -e "  audio/fx/" \
  -e "  renders/rough/release_1440p/audio.wav" -e "  renders/final/${P}_1440p_$RC.mp4" -e "  renders/shorts/" \
  -e "  renders/final/thumbnail_door." MANIFEST.sha256 | grep -v -e "renders/shorts/work/" -e "audio/fx/bells/test/" |
  sha256sum -c --quiet) || { echo "MANIFEST.sha256 is stale" >&2; exit 1; }
(grep -F "  assets/gen/" MANIFEST.sha256 | grep -v -e "assets/gen/upscaled/" -e "assets/gen/upscale_test/" \
  -e "assets/gen/snap_plate/" | sha256sum -c --quiet) || { echo "MANIFEST.sha256 is stale (assets/gen)" >&2; exit 1; }
ls -l "$R"
cat "$R/SHA256SUMS"
if [[ ${1:-} == --create ]]; then
  gh release view "$TAG" >/dev/null 2>&1 ||
    gh release create "$TAG" --draft --target main --title "The Twelve Months of (GitHub) Outage v1.0" \
      --notes-file docs/release_notes.md
  for f in "${FILES[@]}" SHA256SUMS; do
    have=$(gh release view "$TAG" --json assets -q ".assets[] | select(.name == \"$f\") | .size")
    if [[ $have == "$(stat -c %s "$R/$f")" ]]; then echo "$f: uploaded"; continue; fi
    gh release upload "$TAG" "$R/$f" --clobber
    echo "$f: uploaded now"
  done
fi
