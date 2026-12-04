#!/usr/bin/env bash
set -euo pipefail
# Pull missing full-video (fcamera.hevc + ecamera.hevc + rlog.zst) segments ranked by H1-H10 priority
COMMA_HOST="${1:-comma@comma-4.local}"
OUT_DIR="${2:-./muscat_segments}"
mkdir -p "$OUT_DIR"
# score=20 takeovers=3 hotspots=['H1']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000252--8af1cd8fa5--3/" "$OUT_DIR/00000252--8af1cd8fa5--3/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=19 takeovers=3 hotspots=['H1']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000252--8af1cd8fa5--6/" "$OUT_DIR/00000252--8af1cd8fa5--6/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=18 takeovers=2 hotspots=['H10', 'H3']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000024f--b0fce92362--1/" "$OUT_DIR/0000024f--b0fce92362--1/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=18 takeovers=2 hotspots=['H6', 'H7']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000257--f841ae4189--5/" "$OUT_DIR/00000257--f841ae4189--5/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=13 takeovers=2 hotspots=['H1']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000252--8af1cd8fa5--2/" "$OUT_DIR/00000252--8af1cd8fa5--2/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=13 takeovers=2 hotspots=['H6']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000025a--c92a617bd6--12/" "$OUT_DIR/0000025a--c92a617bd6--12/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=11 takeovers=1 hotspots=['H5']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000250--78b6da1353--1/" "$OUT_DIR/00000250--78b6da1353--1/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=10 takeovers=2 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000237--da010f9404--33/" "$OUT_DIR/00000237--da010f9404--33/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=10 takeovers=2 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000237--da010f9404--49/" "$OUT_DIR/00000237--da010f9404--49/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=10 takeovers=2 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000243--76bb3e2171--15/" "$OUT_DIR/00000243--76bb3e2171--15/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=10 takeovers=2 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000269--ed8582dba5--13/" "$OUT_DIR/00000269--ed8582dba5--13/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=10 takeovers=1 hotspots=['H9']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000257--f841ae4189--6/" "$OUT_DIR/00000257--f841ae4189--6/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=9 takeovers=1 hotspots=['H4']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000252--8af1cd8fa5--1/" "$OUT_DIR/00000252--8af1cd8fa5--1/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=9 takeovers=1 hotspots=['H5']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000256--0bce5b2d91--2/" "$OUT_DIR/00000256--0bce5b2d91--2/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=9 takeovers=1 hotspots=['H5']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000252--8af1cd8fa5--5/" "$OUT_DIR/00000252--8af1cd8fa5--5/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=9 takeovers=1 hotspots=['H1']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000256--0bce5b2d91--3/" "$OUT_DIR/00000256--0bce5b2d91--3/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=8 takeovers=1 hotspots=['H1']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000239--0e682c2905--0/" "$OUT_DIR/00000239--0e682c2905--0/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=8 takeovers=1 hotspots=['H6']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000025d--96c19db366--3/" "$OUT_DIR/0000025d--96c19db366--3/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=8 takeovers=1 hotspots=['H1']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000220--ab4519cedb--2/" "$OUT_DIR/00000220--ab4519cedb--2/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=8 takeovers=1 hotspots=['H6']
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000258--6750025a21--4/" "$OUT_DIR/00000258--6750025a21--4/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=6 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000259--2195451687--17/" "$OUT_DIR/00000259--2195451687--17/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=6 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000025a--c92a617bd6--4/" "$OUT_DIR/0000025a--c92a617bd6--4/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000021e--b6c9f77c08--5/" "$OUT_DIR/0000021e--b6c9f77c08--5/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000259--2195451687--9/" "$OUT_DIR/00000259--2195451687--9/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000264--40a64b73ad--4/" "$OUT_DIR/00000264--40a64b73ad--4/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000030--0478df2f5c--6/" "$OUT_DIR/00000030--0478df2f5c--6/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000237--da010f9404--52/" "$OUT_DIR/00000237--da010f9404--52/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000237--da010f9404--54/" "$OUT_DIR/00000237--da010f9404--54/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000237--da010f9404--59/" "$OUT_DIR/00000237--da010f9404--59/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000238--f6759d6805--7/" "$OUT_DIR/00000238--f6759d6805--7/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000238--f6759d6805--12/" "$OUT_DIR/00000238--f6759d6805--12/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000243--76bb3e2171--8/" "$OUT_DIR/00000243--76bb3e2171--8/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000243--76bb3e2171--17/" "$OUT_DIR/00000243--76bb3e2171--17/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000257--f841ae4189--4/" "$OUT_DIR/00000257--f841ae4189--4/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000257--f841ae4189--10/" "$OUT_DIR/00000257--f841ae4189--10/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000268--e1083b4531--5/" "$OUT_DIR/00000268--e1083b4531--5/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000268--e1083b4531--7/" "$OUT_DIR/00000268--e1083b4531--7/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000268--e1083b4531--8/" "$OUT_DIR/00000268--e1083b4531--8/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000269--ed8582dba5--15/" "$OUT_DIR/00000269--ed8582dba5--15/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000269--ed8582dba5--18/" "$OUT_DIR/00000269--ed8582dba5--18/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=5 takeovers=1 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000269--ed8582dba5--19/" "$OUT_DIR/00000269--ed8582dba5--19/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=4 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000249--504939f7f5--7/" "$OUT_DIR/00000249--504939f7f5--7/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=3 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000245--6428566cba--1/" "$OUT_DIR/00000245--6428566cba--1/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=3 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000022b--e1db59da58--2/" "$OUT_DIR/0000022b--e1db59da58--2/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=3 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000230--1d12f1d11d--2/" "$OUT_DIR/00000230--1d12f1d11d--2/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=3 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000237--da010f9404--6/" "$OUT_DIR/00000237--da010f9404--6/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=3 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000024e--6d642a87bb--1/" "$OUT_DIR/0000024e--6d642a87bb--1/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=3 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000250--78b6da1353--2/" "$OUT_DIR/00000250--78b6da1353--2/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=3 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000251--e5f51cef48--2/" "$OUT_DIR/00000251--e5f51cef48--2/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=3 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000255--95ded5c165--1/" "$OUT_DIR/00000255--95ded5c165--1/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=2 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000022f--131115f260--3/" "$OUT_DIR/0000022f--131115f260--3/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=2 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000238--f6759d6805--6/" "$OUT_DIR/00000238--f6759d6805--6/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=2 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000022b--e1db59da58--4/" "$OUT_DIR/0000022b--e1db59da58--4/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=2 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000233--3ffedd1384--0/" "$OUT_DIR/00000233--3ffedd1384--0/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=2 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000023a--bf1c535f57--1/" "$OUT_DIR/0000023a--bf1c535f57--1/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=2 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000249--504939f7f5--3/" "$OUT_DIR/00000249--504939f7f5--3/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=2 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000252--8af1cd8fa5--7/" "$OUT_DIR/00000252--8af1cd8fa5--7/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=2 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/00000256--0bce5b2d91--1/" "$OUT_DIR/00000256--0bce5b2d91--1/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=2 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000025d--96c19db366--4/" "$OUT_DIR/0000025d--96c19db366--4/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
# score=2 takeovers=0 hotspots=[]
rsync -avP "$COMMA_HOST:/data/media/0/realdata/0000025e--52e4b30f4e--2/" "$OUT_DIR/0000025e--52e4b30f4e--2/" --include="fcamera.hevc" --include="ecamera.hevc" --include="rlog.zst" --exclude="*" || true
