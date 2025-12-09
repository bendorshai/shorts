-- regular: too long
select * from (
select _current_hosts.*
from (select h.*
      from (visual_reconnaissance.hosts h 
      join visual_reconnaissance.loads l 
      on (h.subscription_id = l.subscription_id and 
          h.as_of_date = l.as_of_date and 
          l.is_current = 1)) 
      union 
      select '-1' AS sk,ah.subscription_id AS subscription_id,ah.host AS host,ah.ip_address AS ip_address,ah.region AS region,ah.country AS country,ah.latitude AS latitude,ah.longitude AS longitude,ah.http_banner AS http_banner,ah.http_server AS http_server,ah.data_origin AS data_origin,'0' AS as_of_date 
      from visual_reconnaissance.added_hosts ah) _current_hosts 
where not(
  (_current_hosts.subscription_id,
   _current_hosts.host,
   _current_hosts.ip_address) 
   in 
  (select dh.subscription_id AS subscription_id,dh.host AS host,dh.ip_address AS ip_address 
   from visual_reconnaissance.deleted_hosts dh))) t
where subscription_id = 709;

-- ok
select * from visual_reconnaissance.hosts
where subscription_id = 709;

-- without dh: too long
select * from (
select _current_hosts.*
from (select h.*
      from (visual_reconnaissance.hosts h 
      join visual_reconnaissance.loads l 
      on (h.subscription_id = l.subscription_id and 
          h.as_of_date = l.as_of_date and 
          l.is_current = 1)) 
      union 
      select '-1' AS sk,ah.subscription_id AS subscription_id,ah.host AS host,ah.ip_address AS ip_address,ah.region AS region,ah.country AS country,ah.latitude AS latitude,ah.longitude AS longitude,ah.http_banner AS http_banner,ah.http_server AS http_server,ah.data_origin AS data_origin,'0' AS as_of_date 
      from visual_reconnaissance.added_hosts ah) _current_hosts ) t
where subscription_id = 709;


-- without ah: too long
select * from (
select _current_hosts.*
from (select h.*
      from (visual_reconnaissance.hosts h 
      join visual_reconnaissance.loads l 
      on (h.subscription_id = l.subscription_id and 
          h.as_of_date = l.as_of_date and 
          l.is_current = 1))) _current_hosts 
where not(
  (_current_hosts.subscription_id,
   _current_hosts.host,
   _current_hosts.ip_address) 
   in 
  (select dh.subscription_id AS subscription_id,dh.host AS host,dh.ip_address AS ip_address 
   from visual_reconnaissance.deleted_hosts dh))) t
where subscription_id = 709;

-- without ah & dh: too long
select * from (
select _current_hosts.*
from (select h.*
      from (visual_reconnaissance.hosts h 
      join visual_reconnaissance.loads l 
      on (h.subscription_id = l.subscription_id and 
          h.as_of_date = l.as_of_date and 
          l.is_current = 1))) _current_hosts) t
where subscription_id = 709;

-- without loads: too long
select * from (
select _current_hosts.*
from (select h.*
      from (visual_reconnaissance.hosts h) 
      union 
      select '-1' AS sk,ah.subscription_id AS subscription_id,ah.host AS host,ah.ip_address AS ip_address,ah.region AS region,ah.country AS country,ah.latitude AS latitude,ah.longitude AS longitude,ah.http_banner AS http_banner,ah.http_server AS http_server,ah.data_origin AS data_origin,'0' AS as_of_date 
      from visual_reconnaissance.added_hosts ah) _current_hosts 
where not(
  (_current_hosts.subscription_id,
   _current_hosts.host,
   _current_hosts.ip_address) 
   in 
  (select dh.subscription_id AS subscription_id,dh.host AS host,dh.ip_address AS ip_address 
   from visual_reconnaissance.deleted_hosts dh))) t
where subscription_id = 709;


-- without ah & dh & loads: too long
select * from (
select _current_hosts.*
from (select h.*
      from (visual_reconnaissance.hosts h )) _current_hosts) t
where subscription_id = 709;

-- ok
select * from visual_reconnaissance.hosts
where subscription_id = 709;

-- too long!!!
select * from (select * from (select * from visual_reconnaissance.hosts)t)t
where subscription_id = 709;

-- lost my mind...
