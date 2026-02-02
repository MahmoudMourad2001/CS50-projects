SELECT first_name AS 'first', last_name ,debut
FROM players
WHERE birth_city ='Pittsburgh'
 AND birth_state ='PA'
 ORDER BY debut DESC ,first_name ASC ,last_name ASC ;
