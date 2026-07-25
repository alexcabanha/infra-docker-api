<?php
require_once __DIR__ . '/../api_client.php';

$response = api_request('GET', '/produtos');
$produtos = $response['body'] ?? [];

echo "Requisicao atendida PELO CONTAINER: " . $SERVER['HOSTNAME'];

echo "<pre>";
print_r($produtos);
echo "</pre>";

exit;