  stringstream choix(argv[12]);
  string nom;
  int i=0;
  while(choix>>nom){if(nom==a.name)ranks[a.id]=.01*(++i);else ++i;}
