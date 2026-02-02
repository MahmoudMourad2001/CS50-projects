SELECT title
FROM episodes
WHERE strftime('%Y', air_date) = '2007' AND season = 6 ;
