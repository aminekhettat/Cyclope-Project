#include "carre.h"
#include <cassert>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <jpeglib.h>
using Octets=std::vector<uint8_t>;
struct Lecture {
 jpeg_decompress_struct d{};
 jpeg_error_mgr err{};
 jvirt_barray_ptr *coeff;
 Lecture(const Octets &v){
  d.err=jpeg_std_error(&err);
  jpeg_create_decompress(&d);
  jpeg_mem_src(&d,v.data(),v.size());
  assert(jpeg_read_header(&d,true)==JPEG_HEADER_OK);
  coeff=jpeg_read_coefficients(&d);
 }
 ~Lecture(){jpeg_finish_decompress(&d);jpeg_destroy_decompress(&d);}
};
static Octets generer(int h,int v,int qualite,int motif,int type=0){
 jpeg_compress_struct c{};jpeg_error_mgr e{};
 c.err=jpeg_std_error(&e);jpeg_create_compress(&c);
 unsigned char *data=nullptr;unsigned long taille=0;
 jpeg_mem_dest(&c,&data,&taille);
 c.image_width=type==1?800:1024;c.image_height=768;
 c.input_components=3;c.in_color_space=JCS_RGB;jpeg_set_defaults(&c);
 jpeg_set_quality(&c,qualite,true);
 c.comp_info[0].h_samp_factor=h;c.comp_info[0].v_samp_factor=v;
 if(type==2)jpeg_simple_progression(&c);
 if(type==3)c.restart_interval=4;
 jpeg_start_compress(&c,true);
 unsigned u=417;
 while(c.next_scanline<c.image_height){
  uint8_t line[3072];JSAMPROW ptr=line;int y=c.next_scanline;
  for(int x=0;x<1024;x++)for(int k=0;k<3;k++){
   u=u*1664525u+1013904223u;
   line[x*3+k]=motif==0?(x*(k+1)+y*(k+3))/5:motif==1?u>>24:((x/16+y/8+k)%2)*255;
  }
  jpeg_write_scanlines(&c,&ptr,1);
 }
 jpeg_finish_compress(&c);Octets result(data,data+taille);free(data);jpeg_destroy_compress(&c);
 return result;
}
static Octets pixels(const Octets &v){
 jpeg_decompress_struct d{};jpeg_error_mgr e{};
 d.err=jpeg_std_error(&e);jpeg_create_decompress(&d);
 jpeg_mem_src(&d,v.data(),v.size());jpeg_read_header(&d,true);jpeg_start_decompress(&d);
 Octets a(d.output_width*d.output_height*3);
 while(d.output_scanline<d.output_height){
  JSAMPROW p=a.data()+d.output_scanline*d.output_width*3;
  jpeg_read_scanlines(&d,&p,1);
 }
 jpeg_finish_decompress(&d);jpeg_destroy_decompress(&d);return a;
}
static size_t reference(const Octets &rgb){
 jpeg_compress_struct c{};jpeg_error_mgr e{};
 c.err=jpeg_std_error(&e);jpeg_create_compress(&c);
 unsigned char *data=nullptr;unsigned long taille=0;
 jpeg_mem_dest(&c,&data,&taille);
 c.image_width=640;c.image_height=640;c.input_components=3;c.in_color_space=JCS_RGB;
 jpeg_set_defaults(&c);jpeg_set_quality(&c,60,true);
 jpeg_start_compress(&c,true);
 while(c.next_scanline<640){
  uint8_t line[1920];JSAMPROW ptr=line;
  for(int x=0;x<640;x++)for(int k=0;k<3;k++){
   unsigned a=rgb[3*((64+c.next_scanline)*1024+192+x)+k];
   line[3*x+k]=k==1?((a&252)|(a>>6)):((a&248)|(a>>5));
  }
  jpeg_write_scanlines(&c,&ptr,1);
 }
 jpeg_finish_compress(&c);free(data);jpeg_destroy_compress(&c);return taille;
}
int main(){
 printf("horizontal;vertical;qualite;motif;source;sortie;reserve;coefficients;pixels_differents;interieur;ecart_max_canal;temoin\n");
 for(int mode=0;mode<3;mode++)for(int q:{40,60,90})for(int motif=0;motif<3;motif++){
  int h=mode?2:1,v=mode==2?2:1;
  Octets a=generer(h,v,q,motif);size_t n=0,cap=std::min(size_t(819200),2*a.size()+2048);
  Octets b(cap+32,0xad);
  assert(carre::couper(a.data(),a.size(),b.data(),cap,n));
  for(size_t i=cap;i<b.size();i++)assert(b[i]==0xad);
  b.resize(n);
  Lecture src(a),dst(b);
  assert(dst.d.image_width==640 && dst.d.image_height==640);
  size_t compte=0;
  for(int k=0;k<3;k++){
   auto info=dst.d.comp_info[k];
   assert(!memcmp(src.d.comp_info[k].quant_table->quantval,info.quant_table->quantval,sizeof(info.quant_table->quantval)));
   for(unsigned y=0;y<info.height_in_blocks;y++){
    JBLOCKROW p=(*src.d.mem->access_virt_barray)((j_common_ptr)&src.d,src.coeff[k],y+8*info.v_samp_factor/v,1,FALSE)[0];
    JBLOCKROW r=(*dst.d.mem->access_virt_barray)((j_common_ptr)&dst.d,dst.coeff[k],y,1,FALSE)[0];
    assert(!memcmp(p+24*info.h_samp_factor/h,r,info.width_in_blocks*sizeof(JBLOCK)));
    compte+=64*info.width_in_blocks;
   }
  }
  auto pa=pixels(a),pb=pixels(b);int diff=0,inter=0,ecart=0;
  for(int y=0;y<640;y++)for(int x=0;x<640;x++){
   int m=0;
   for(int k=0;k<3;k++)m=std::max(m,abs(pa[3*((y+64)*1024+x+192)+k]-pb[3*(640*y+x)+k]));
   if(m){diff++;inter+=x>0 && y>0 && x<639 && y<639;ecart=std::max(ecart,m);}
  }
  assert(!inter);
  printf("%d;%d;%d;%d;%zu;%zu;%zu;%zu;%d;%d;%d;%zu\n",h,v,q,motif,a.size(),n,cap,compte,diff,inter,ecart,reference(pa));
  size_t z;
  assert(!carre::couper(a.data(),a.size(),b.data(),n-1,z)&&z==0);
  for(size_t l:{size_t(0),size_t(3),a.size()/2,a.size()-1})assert(!carre::couper(a.data(),l,b.data(),n,z)&&z==0);
 }
 for(int t=1;t<=3;t++){
  auto a=generer(2,2,60,0,t);Octets b(819200);size_t n;
  assert(!carre::couper(a.data(),a.size(),b.data(),b.size(),n)&&n==0);
 }
}
