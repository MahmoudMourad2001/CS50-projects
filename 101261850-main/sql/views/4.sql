SELECT COUNT(*) AS Eastern_Capital_count
FROM views
WHERE artist = 'Hiroshige'
  AND english_title LIKE '%Eastern Capital%';
