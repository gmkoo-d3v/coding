select count(*) as FISH_COUNT, N.FISH_NAME
from FISH_INFO i join FISH_NAME_INFO n on i.FISH_TYPE = n.FISH_TYPE
group by i.FISH_TYPE, n.FISH_NAME
order by FISH_COUNT desc;