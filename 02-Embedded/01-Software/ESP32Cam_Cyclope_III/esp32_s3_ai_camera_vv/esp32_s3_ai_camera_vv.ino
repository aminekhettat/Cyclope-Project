#include "esp_camera.h"
#include <WiFi.h>
#include <WebServer.h>

#include "img_converters.h"

#include "esp_https_server.h"
#include "certificates.h"
#include <string.h>

/////////////////////////////////////
//il faut installer la bibliotheque ESP_New_JPEG
//https://github.com/sunfounder/arduino-esp-new-jpeg
#include "esp_jpeg_dec.h"
#include "esp_jpeg_enc.h"

httpd_handle_t httpsServer = NULL;
esp_err_t handleHttpsStream(httpd_req_t *req);

//brochage DFR1154
#define PWDN_GPIO_NUM   -1
#define RESET_GPIO_NUM  -1
#define XCLK_GPIO_NUM    5

#define Y9_GPIO_NUM      4
#define Y8_GPIO_NUM      6
#define Y7_GPIO_NUM      7
#define Y6_GPIO_NUM     14
#define Y5_GPIO_NUM     17
#define Y4_GPIO_NUM     21
#define Y3_GPIO_NUM     18
#define Y2_GPIO_NUM     16

#define VSYNC_GPIO_NUM   1
#define HREF_GPIO_NUM    2
#define PCLK_GPIO_NUM   15

#define SIOD_GPIO_NUM    8
#define SIOC_GPIO_NUM    9

//wifi (pour le test ca sera mon telephone...)

//nom du reseau
const char* ssid = "The's Galaxy A52s 5G";//The's Galaxy A52s 5G
//mot de passe
const char* password = "sbmw5997";//sbmw5997

// /!\ IP peut changer d'un redémarage à un autre /!\
//https://adresseIP/           //lien pour vérifier connexion
//https://adresseIP/capture    //lien pour demander image
//https://adresseIP/stream     //lien pour demander flux video
//https://192.168.3.197/stream

//serveur HTTP
WebServer server(80); //80 pour http...

bool initCamera() {
  camera_config_t config = {};

  config.ledc_channel = LEDC_CHANNEL_0;
  config.ledc_timer = LEDC_TIMER_0;

  config.pin_d0 = Y2_GPIO_NUM;
  config.pin_d1 = Y3_GPIO_NUM;
  config.pin_d2 = Y4_GPIO_NUM;
  config.pin_d3 = Y5_GPIO_NUM;
  config.pin_d4 = Y6_GPIO_NUM;
  config.pin_d5 = Y7_GPIO_NUM;
  config.pin_d6 = Y8_GPIO_NUM;
  config.pin_d7 = Y9_GPIO_NUM;

  config.pin_xclk = XCLK_GPIO_NUM;
  config.pin_pclk = PCLK_GPIO_NUM;
  config.pin_vsync = VSYNC_GPIO_NUM;
  config.pin_href = HREF_GPIO_NUM;

  config.pin_sccb_sda = SIOD_GPIO_NUM;
  config.pin_sccb_scl = SIOC_GPIO_NUM;

  config.pin_pwdn = PWDN_GPIO_NUM;
  config.pin_reset = RESET_GPIO_NUM;

  config.xclk_freq_hz = 20000000;
  config.pixel_format = PIXFORMAT_JPEG;

  //config.frame_size = FRAMESIZE_VGA; //resolution 640x480
  config.frame_size = FRAMESIZE_XGA; //resolution 1024x768
  config.jpeg_quality = 5; //12
  config.fb_count = 1;
  config.fb_location = CAMERA_FB_IN_PSRAM;
  config.grab_mode = CAMERA_GRAB_WHEN_EMPTY;

  return esp_camera_init(&config) == ESP_OK;
}

//fonction pour la page d'acceuil
void handleRoot() {
  server.send(200, "text/plain","serveur HTTP DFR1154 ok");//200 est la reponse HTTP pour dire que la requete a reussie
}

//Page d'accueil HTTPS
esp_err_t handleHttpsRoot(httpd_req_t *req)
{
    const char *message = "Serveur HTTPS Cyclope OK";

    httpd_resp_set_type(req, "text/plain");
    return httpd_resp_send(req, message, HTTPD_RESP_USE_STRLEN);
}


//Demarrage du serveur HTTPS
bool startHttpsServer()
{
    httpd_ssl_config_t config = HTTPD_SSL_CONFIG_DEFAULT();

    //Certificat et cle privee
    config.servercert = (const uint8_t *)server_cert;
    config.servercert_len = strlen(server_cert) + 1;

    config.prvtkey_pem = (const uint8_t *)server_key;
    config.prvtkey_len = strlen(server_key) + 1;

    //Demarrage du serveur
    esp_err_t ret = httpd_ssl_start(&httpsServer, &config);

    if (ret != ESP_OK)
    {
      Serial.printf("Erreur route HTTPS /stream : %d\n", ret);
      httpd_ssl_stop(httpsServer);
      httpsServer = NULL;
      return false;
    }

    //Creation route /
    httpd_uri_t root = {};
    root.uri = "/";
    root.method = HTTP_GET;
    root.handler = handleHttpsRoot;
    root.user_ctx = NULL;

    ret = httpd_register_uri_handler(httpsServer, &root);

    if (ret != ESP_OK)
    {
        Serial.printf("Erreur route HTTPS : %d\n", ret);
        httpd_ssl_stop(httpsServer);
        httpsServer = NULL;
        return false;
    }

    Serial.println("Serveur HTTPS demarre sur le port 443");

    //Creation route /stream
    httpd_uri_t stream = {};
    stream.uri = "/stream";
    stream.method = HTTP_GET;
    stream.handler = handleHttpsStream;
    stream.user_ctx = NULL;

    ret = httpd_register_uri_handler(httpsServer, &stream);

    if (ret != ESP_OK)
    {
        Serial.printf("Erreur route HTTPS /stream : %d\n", ret);
        return false;
    }

    Serial.println("Route HTTPS /stream disponible");

    return true;
}

//capture et envoie 1 image JPEG via http
void handleCapture() {
  camera_fb_t *fb = esp_camera_fb_get();

  if (!fb) {
    server.send(500, "text/plain", "erreur capture");//500 pour erreur interne serveur
    return;
  }

  WiFiClient client = server.client();

  client.println("HTTP/1.1 200 OK");
  client.println("Content-Type: image/jpeg");
  client.printf("Content-Length: %u\r\n", fb->len);
  client.println("Connection: close");
  client.println();

  client.write(fb->buf, fb->len);

  esp_camera_fb_return(fb);
  client.stop();

  Serial.println("image envoyee");
}



//envoi continu d'images JPEG (flux MJPEG)
void handleStream() {

  WiFiClient client = server.client();

  //entêtes HTTP indiquant qu'on envoie flux MJPEG
  client.println("HTTP/1.1 200 OK");
  client.println("Content-Type: multipart/x-mixed-replace; boundary=frame");
  client.println("Access-Control-Allow-Origin: *");
  client.println("Cache-Control: no-cache");
  client.println("Connection: close");
  client.println();

  //tant que client connecté, on envoie des images
  while (client.connected()) {

    if (!client.connected()) {
      break;
    }

    camera_fb_t *fb = esp_camera_fb_get();

    if (!fb) {
      Serial.println("erreur capture image");
      delay(100);
      continue;
    }

    //debut d'une nouvelle image dans le flux
    client.println("--frame");
    client.println("Content-Type: image/jpeg");
    client.printf("Content-Length: %u\r\n", fb->len);
    client.println();

    //envoi des données JPEG
    client.write(fb->buf, fb->len);
    client.println();

    //libération buffer pour la prochaine capture
    esp_camera_fb_return(fb);

    //delay pause entre deux images
    //delay(33);//en ms (pour 30fps => 33)
    //delay(100);//10fps
    delay(200);//5fps
  }

  client.stop();
  Serial.println("client deconnecte du stream");
}


bool cropAndEncodeJPEG(camera_fb_t *fb, uint8_t **jpegOut, size_t *jpegLen)
{
  const int CROP_W = 640;
  const int CROP_H = 640;

  *jpegOut = NULL;
  *jpegLen = 0;

  //config decodeur jpg en map rgb
  /////////////////////////////////////////////////////////////
  jpeg_dec_config_t decConfig = DEFAULT_JPEG_DEC_CONFIG();
  decConfig.output_type = JPEG_PIXEL_FORMAT_RGB565_LE;

  /////////////////////////////////////////////////////////////

  jpeg_dec_handle_t decoder = NULL;

  if (jpeg_dec_open(&decConfig, &decoder) != JPEG_ERR_OK)
  {
    return false;
  }

  jpeg_dec_io_t decIO = {};
  jpeg_dec_header_info_t info = {};

  decIO.inbuf = fb->buf;
  decIO.inbuf_len = fb->len;

  //lecture dimensions JPEG
  jpeg_error_t ret = jpeg_dec_parse_header(decoder, &decIO, &info);

  if (ret != JPEG_ERR_OK || info.width != 1024 || info.height != 768)
  {
    jpeg_dec_close(decoder);
    return false;
  }

  //alloc image RGB565
  size_t rgbSize = info.width * info.height * 2;

  uint8_t *rgb = (uint8_t *)jpeg_calloc_align(rgbSize, 16);

  if (rgb == NULL)
  {
    jpeg_dec_close(decoder);
    return false;
  }

  decIO.outbuf = rgb;
  decIO.out_size = rgbSize;

  ret = jpeg_dec_process(decoder, &decIO);
  jpeg_dec_close(decoder);

  if (ret != JPEG_ERR_OK)
  {
    jpeg_free_align(rgb);
    return false;
  }

  //alloc img recadree
  size_t cropSize = CROP_W * CROP_H * 2;

  uint8_t *crop = (uint8_t *)jpeg_calloc_align(cropSize, 16);

  if (crop == NULL)
  {
    jpeg_free_align(rgb);
    return false;
  }

  //coord du crop central
  const int xStart = (info.width - CROP_W) / 2;
  const int yStart = (info.height - CROP_H) / 2;

  //copie ligne par ligne
  for (int y = 0; y < CROP_H; y++)
  {
    memcpy(
      crop + y * CROP_W * 2,
      rgb + ((y + yStart) * info.width + xStart) * 2,
      CROP_W * 2
    );
  }

  jpeg_free_align(rgb);

  //config encodeur map rgb en jpeg
  /////////////////////////////////////////////////////////////
  jpeg_enc_config_t encConfig = DEFAULT_JPEG_ENC_CONFIG();

  encConfig.width = CROP_W;
  encConfig.height = CROP_H;
  encConfig.src_type = JPEG_PIXEL_FORMAT_RGB565_LE;
  encConfig.subsampling = JPEG_SUBSAMPLE_420;
  encConfig.quality = 60;
  encConfig.task_enable = false;

  /////////////////////////////////////////////////////////////

  jpeg_enc_handle_t encoder = NULL;

  ret = jpeg_enc_open(&encConfig, &encoder);

  if (ret != JPEG_ERR_OK)
  {
    jpeg_free_align(crop);
    return false;
  }

  //buffer JPEGsortie
  size_t maxJpegSize = cropSize;
  uint8_t *jpeg = (uint8_t *)ps_malloc(maxJpegSize);

  if (jpeg == NULL)
  {
    jpeg_enc_close(encoder);
    jpeg_free_align(crop);
    return false;
  }

  int outputSize = 0;

  ret = jpeg_enc_process(encoder,crop,cropSize,jpeg,maxJpegSize,&outputSize);

  jpeg_enc_close(encoder);
  jpeg_free_align(crop);

  if (ret != JPEG_ERR_OK || outputSize <= 0)
  {
    free(jpeg);
    return false;
  }

  *jpegOut = jpeg;
  *jpegLen = outputSize;

  return true;
}

//Flux video HTTPS
/*
esp_err_t handleHttpsStream(httpd_req_t *req)
{
    esp_err_t ret;

    //Type de reponseflux MJPEG
    httpd_resp_set_type(req, "multipart/x-mixed-replace; boundary=frame");
    httpd_resp_set_hdr(req, "Cache-Control", "no-cache");
    httpd_resp_set_hdr(req, "Access-Control-Allow-Origin", "*");

    while (true)
    {
        camera_fb_t *fb = esp_camera_fb_get();

        if (!fb)
        {
            Serial.println("Erreur capture image");
            delay(100);
            continue;
        }

        //Entete de la partie JPEG
        char partHeader[128];

        snprintf(partHeader, sizeof(partHeader),
                 "--frame\r\n"
                 "Content-Type: image/jpeg\r\n"
                 "Content-Length: %u\r\n\r\n",
                 (unsigned int)fb->len);

        //Envoi entete
        ret = httpd_resp_send_chunk(req, partHeader, strlen(partHeader));

        //Envoi image JPEG
        if (ret == ESP_OK)
        {
            ret = httpd_resp_send_chunk(
                req,
                (const char *)fb->buf,
                fb->len
            );
        }

        //Fin de la partie
        if (ret == ESP_OK)
        {
            ret = httpd_resp_send_chunk(req, "\r\n", 2);
        }

        //Liberation buffer camera
        esp_camera_fb_return(fb);

        if (ret != ESP_OK)
        {
            Serial.println("Client deconnecte stream HTTPS");
            break;
        }
        delay(200);//5fps
    }

    return ret;
}*/

//Flux video HTTPS
esp_err_t handleHttpsStream(httpd_req_t *req)
{
  esp_err_t ret;

  httpd_resp_set_type(req, "multipart/x-mixed-replace; boundary=frame");
  httpd_resp_set_hdr(req, "Cache-Control", "no-cache");
  httpd_resp_set_hdr(req, "Access-Control-Allow-Origin", "*");

  while (true)
  {
    camera_fb_t *fb = esp_camera_fb_get();

    if (!fb)
    {
      Serial.println("Erreur capture image");
      delay(100);
      continue;
    }

    //recadrage et encodage JPEG
    uint8_t *jpegOut = NULL;
    size_t jpegLen = 0;

    bool success = cropAndEncodeJPEG(fb, &jpegOut, &jpegLen);

    //liberation du buffer camera
    esp_camera_fb_return(fb);

    if (!success)
    {
      Serial.println("Erreur crop/encodage JPEG");
      delay(200);
      continue;
    }

    //entete partie JPEG
    char partHeader[128];

    snprintf(partHeader, sizeof(partHeader),
            "--frame\r\n"
            "Content-Type: image/jpeg\r\n"
            "Content-Length: %u\r\n\r\n",
            (unsigned int)jpegLen
            );

    //envoi entete
    ret = httpd_resp_send_chunk(req, partHeader, strlen(partHeader));

    //envoi image recadree
    if (ret == ESP_OK)
    {
      ret = httpd_resp_send_chunk(req,(const char *)jpegOut,jpegLen);
    }

    //fin de la partie
    if (ret == ESP_OK)
    {
      ret = httpd_resp_send_chunk(req, "\r\n", 2);
    }

    //liberation du JPEG
    free(jpegOut);

    if (ret != ESP_OK)
    {
      Serial.println("Client deconnecte stream HTTPS");
      break;
    }

    delay(200); //5fps
  }

  return ret;
}

void setup() {
  Serial.begin(115200);

  //Init Camera
  ///////////////////////////////////////////////////
  Serial.println("init camera...");

  if (!initCamera()) {
    Serial.println("rrreur camera");
    return;
  }

  sensor_t *s = esp_camera_sensor_get();

  s->set_vflip(s, 1);   //Inversion verticale

  Serial.println("camera initialisee");
  ///////////////////////////////////////////////////
  //Init Serveur
  ///////////////////////////////////////////////////
  WiFi.begin(ssid, password);

  Serial.print("connexion wifi");

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  if (WiFi.status() == WL_CONNECTED)
  {
    startHttpsServer();
  }

  Serial.println("\nwifi connecte");
  Serial.print("adresse ip:");
  Serial.println(WiFi.localIP());

  server.on("/", HTTP_GET, handleRoot);
  server.on("/capture", HTTP_GET, handleCapture);
  server.on("/stream", HTTP_GET, handleStream);

  server.begin();

  Serial.println("serveur http demarre");
  ///////////////////////////////////////////////////
  WiFi.localIP();
}

void loop() {
  server.handleClient();
}